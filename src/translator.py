"""
Generation of technical fiches in French from Gitee metadata + README.

Architecture:
- deterministic extractors (Directory Structure parser, hardware chipsets)
- analytical enrichment via Claude API (Haiku) for Problem solved, How it works,
  Chinese specificity, Type, Western equivalent
- objective metadata (maturity, language, score) computed locally

The ANTHROPIC_API_KEY key is read from .env (project root) or os.environ.
Without a key, fallback on default values (truncated description, ORG_SPECIFICITE).
"""

import json
import logging
import os
import threading
import re
from datetime import datetime, timezone
from pathlib import Path

from anthropic import Anthropic


log = logging.getLogger("minerva.translator")

ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = ROOT / ".env"

CLAUDE_MODEL = "claude-haiku-4-5-20251001"
CLAUDE_MAX_TOKENS = 800
# No sampling temperature: the parameter was removed from Messages.create in the
# anthropic SDK 2.x (see the LLM-health post-mortem below).
CLAUDE_MAX_RETRIES = 4  # SDK-level retry sur 429/5xx avec backoff exponentiel

ALLOWED_TYPES = {
    "RTOS", "Framework", "Library", "Driver",
    "Board Support Package", "Documentation", "Tool", "Application",
}

# ─── Internationalization (i18n) ─────────────────────────────────────────
# Minerva produces fiches in English (default language) and in French
# (language 2). Each language has its field labels, its maturity
# categories, and its LLM prompt. The language is passed as a parameter (`lang`)
# to generate_fiche / _call_claude_for_fiche. Default: "en".

DEFAULT_LANG = "en"

# Labels of the markdown fiche fields, per language. The order is fixed on the
# generate_fiche side; this mapping only translates the labels.
FIELD_LABELS = {
    "en": {
        "type": "Type",
        "domain": "Domain",
        "score": "Relevance score",
        "problem": "Problem solved",
        "how": "How it works",
        "specificity": "Chinese specificity",
        "equivalent": "Western equivalent",
        "maturity": "Maturity",
        "language": "Language",
    },
    "fr": {
        "type": "Type",
        "domain": "Domaine",
        "score": "Score de pertinence",
        "problem": "Problème résolu",
        "how": "Comment ça marche",
        "specificity": "Spécificité chinoise",
        "equivalent": "Équivalent occidental",
        "maturity": "Maturité",
        "language": "Langue",
    },
}

# Maturity categories (field value), per language.
MATURITY_LABELS = {
    "en": {"archived": "Archived", "stable": "Stable", "active": "Active",
           "experimental": "Experimental", "updated": "updated"},
    "fr": {"archived": "Archivé", "stable": "Stable", "active": "Actif",
           "experimental": "Expérimental", "updated": "mis à jour"},
}

# Value of the "Language" field (language of the repo), per fiche language.
CODE_LANGUAGE_LABELS = {
    "en": {"CN": "Chinese", "EN": "English", "BI": "Bilingual CN-EN"},
    "fr": {"CN": "Chinois", "EN": "Anglais", "BI": "Bilingue CN-EN"},
}

# Translation of domain names (defined in French in domains.json) to
# English for display in the EN fiches. Unknown domain → as-is.
DOMAIN_DISPLAY = {
    "en": {"Embarqué": "Embedded", "IoT": "IoT", "Robotique": "Robotics",
           "Edge AI": "Edge AI"},
    "fr": {"Embarqué": "Embarqué", "IoT": "IoT", "Robotique": "Robotique",
           "Edge AI": "Edge AI"},
}


def _norm_lang(lang: str | None) -> str:
    """Normalizes the language code to 'en' or 'fr' (default 'en')."""
    return "fr" if (lang or "").lower().startswith("fr") else "en"


def _translate_domain(domaine: str, lang: str) -> str:
    """Translates a domain name (or a combination 'A / B') for display."""
    mapping = DOMAIN_DISPLAY[lang]
    parts = [p.strip() for p in domaine.split("/")]
    return " / ".join(mapping.get(p, p) for p in parts)


# ─── Curated vendor facts (content-quality pass, 2026-12-22) ────────────────
# An independent cold audit of the regenerated corpus found the model inventing
# company identity when the README says nothing about it (five different
# identities for Bouffalo Lab, Unitree placed in Beijing, HPMicro called
# "Huami", ncnn credited to the wrong Tencent lab). Identity facts are now
# SUPPLIED, and the prompt forbids stating any that is not supplied or in the
# README. Keep this list short, checked, and boring.
ORG_FACTS: dict[str, str] = {
    "espressifsystems": "Espressif Systems (乐鑫科技, Shanghai) — fabless: it DESIGNS chips and does not manufacture them. Chip table (use it, never contradict it): ESP8266 = single-core Xtensa L106, Wi-Fi 4, no Bluetooth; ESP32 = dual-core Xtensa LX6, Wi-Fi 4, Bluetooth 4.2 (Classic + BLE); ESP32-S2 = single-core Xtensa LX7, Wi-Fi 4, no Bluetooth; ESP32-S3 = dual-core Xtensa LX7, Wi-Fi 4, Bluetooth 5 LE; ESP32-C3 = single-core RISC-V, Wi-Fi 4, Bluetooth 5 LE; ESP32-C6 = RISC-V, Wi-Fi 6, Bluetooth 5 LE, 802.15.4; ESP32-H2 = RISC-V, Bluetooth 5 LE + 802.15.4, no Wi-Fi; ESP32-P4 = dual-core RISC-V, no radio. ESP-IDF is the SDK for the ESP32 families only; the ESP8266 has its own ESP8266_RTOS_SDK, now in maintenance mode: its v3.x releases ALREADY use the ESP-IDF-style structure (do not describe that as a future plan, even if the README still does). All these SDKs are open source (Apache-2.0). Development happens on GitHub (github.com/espressif); this Gitee org is the official mirror.",
    "espressif": "Espressif Systems (乐鑫科技, Shanghai) — fabless: it DESIGNS chips and does not manufacture them. Chip table (use it, never contradict it): ESP8266 = single-core Xtensa L106, Wi-Fi 4, no Bluetooth; ESP32 = dual-core Xtensa LX6, Wi-Fi 4, Bluetooth 4.2 (Classic + BLE); ESP32-S2 = single-core Xtensa LX7, Wi-Fi 4, no Bluetooth; ESP32-S3 = dual-core Xtensa LX7, Wi-Fi 4, Bluetooth 5 LE; ESP32-C3 = single-core RISC-V, Wi-Fi 4, Bluetooth 5 LE; ESP32-C6 = RISC-V, Wi-Fi 6, Bluetooth 5 LE, 802.15.4; ESP32-H2 = RISC-V, Bluetooth 5 LE + 802.15.4, no Wi-Fi; ESP32-P4 = dual-core RISC-V, no radio. ESP-IDF is the SDK for the ESP32 families only; the ESP8266 has its own ESP8266_RTOS_SDK, now in maintenance mode: its v3.x releases ALREADY use the ESP-IDF-style structure (do not describe that as a future plan, even if the README still does). All these SDKs are open source (Apache-2.0).",
    "rtthread": "RT-Thread (睿赛德科技, Shanghai Real-Thread) — the reference open-source RTOS of Chinese origin (started 2006, Apache-2.0), with BSPs for most Chinese MCU vendors (GigaDevice GD32, WCH CH32, HPMicro, Allwinner, Bouffalo Lab, Loongson) as well as STM32/NXP; runs on ARM Cortex-M/R/A, RISC-V and MIPS. Development happens on GitHub (RT-Thread/rt-thread); the Gitee org is a mirror.",
    "rt-thread": "RT-Thread (睿赛德科技, Shanghai Real-Thread) — the reference open-source RTOS of Chinese origin (started 2006, Apache-2.0), with BSPs for most Chinese MCU vendors; runs on ARM Cortex-M/R/A, RISC-V and MIPS.",
    "unitreerobotics": "Unitree Robotics (宇树科技, Hangzhou) — maker of quadruped robots (Go1, Go2, A1, B1, B2), humanoids (H1, G1), the Z1 arm and its own actuators and LiDARs. Current robots (Go2, B2, H1, G1) are programmed through unitree_sdk2, which communicates over DDS (CycloneDDS); older ones (Go1, A1, B1) use unitree_legged_sdk over UDP; the Z1 arm SDK also uses UDP. Go2/B2/A1/Go1/B1 are quadrupeds; H1 and G1 are humanoids; Dex1 and Dex3 are Unitree hands (end-effectors, not robots); the Inspire dexterous hands are made by Inspire Robots, a separate company (do not add a model number the README does not give). unitree_rl_gym trains in NVIDIA Isaac Gym (it derives from ETH Zurich's legged_gym) and uses MuJoCo only for sim-to-sim checks. Unitree's SDK repositories are open source: never call them proprietary.",
    "sophgo": "Sophgo (算能科技) — Chinese fabless chip company that grew out of Bitmain's AI-chip business headquartered in Beijing. Mention ONLY the chip families that this repository's README names. Lines: BM1684 / BM1684X / BM1688 TPU inference SoCs (ARM Cortex-A cores); CV180x / CV181x / SG200x vision SoCs built on T-Head C906 RISC-V cores (SG2000/SG2002 also carry an ARM Cortex-A53), used in Milk-V Duo boards; SG2042 / SG2044 RISC-V server CPUs.",
    "bouffalolab": "Bouffalo Lab (博流智能, Nanjing) — independent Chinese fabless company (not a subsidiary of Alibaba or T-Head) making RISC-V wireless MCUs: BL602/BL604 (Wi-Fi + BLE), BL702/BL704/BL706 (BLE + Zigbee), BL616/BL618 (Wi-Fi 6 + BLE + Zigbee), BL808 (multi-core, uses T-Head cores).",
    "kendryte": "Kendryte is the chip brand of Canaan Inc. (嘉楠科技; headquarters city not on file: do not state one) — RISC-V edge-AI SoCs: K210 (dual-core RV64 with the KPU accelerator), K510, and K230 (T-Head C908 cores with KPU). nncase is Canaan's model compiler for the KPU.",
    "sipeed": "Sipeed (矽速科技, Shenzhen) — maker of low-cost dev boards: Maix series (Kendryte K210), MaixCAM (Sophgo SG2002), Lichee series (Allwinner D1, T-Head TH1520), Tang FPGA boards (Gowin), Longan (GD32V).",
    "embedfire": "Embedfire (野火电子, Dongguan) — Chinese maker of educational development boards and tutorials (STM32, NXP i.MX, HPMicro and others), widely used in Chinese engineering courses.",
    "openluat": "Hezhou / openLuat (合宙通信, Shanghai) — Chinese maker of cellular and Wi-Fi modules (Air724, Air780 series, Air101/Air103 MCUs). LuatOS is its Lua-scripting runtime; it also runs on non-Hezhou parts such as ESP32-C3 (RISC-V). The Air780E is an LTE Cat.1 bis module (not Cat-M / NB-IoT). Do not characterise other Air modules beyond what the README says, and do not write that details are 'not specified in the README' — leave them out.",
    "paddlepaddle": "PaddlePaddle (飞桨) — Baidu's open-source deep-learning framework and model suites. Development happens on GitHub; the Gitee org is a mirror.",
    "baidu": "Baidu (百度, Beijing) — Chinese internet and AI company; maintainer of PaddlePaddle.",
    "tencent": "Tencent (腾讯) is headquartered in Shenzhen. ncnn is maintained by Tencent Youtu Lab (优图实验室; the lab's own location is not on file: do not state one). Development happens on GitHub; the Gitee org is a mirror.",
    "tencentos": "TencentOS-tiny — Tencent's open-source IoT RTOS for MCUs.",
    "alibaba": "Alibaba (阿里巴巴, Hangzhou). MNN is Alibaba's mobile/edge inference engine, developed by its Taobao technology team. Development happens on GitHub; the Gitee org is a mirror.",
    "alios-things": "AliOS Things — Alibaba's open-source IoT operating system for MCUs.",
    "bytedance": "ByteDance (字节跳动, Beijing) — Chinese internet company; its open-source output is mostly server-side and ML tooling.",
    "openharmony": "OpenHarmony — open-source OS project hosted by the OpenAtom Foundation, started from code donated by Huawei; targets devices from MCUs (LiteOS-M kernel) to rich devices (Linux kernel).",
    "openharmony-sig": "OpenHarmony SIG — special-interest-group repos of the OpenHarmony community (OpenAtom Foundation).",
    "openharmony-tpc": "OpenHarmony TPC — third-party components ported to OpenHarmony by its community (OpenAtom Foundation).",
    "rockchip": "Rockchip (瑞芯微, Fuzhou) — Chinese fabless designer of ARM application SoCs (RK3399, RK3568, RK3588) and RV11xx vision SoCs.",
    "allwinner-zh": "Allwinner Technology (全志科技, Zhuhai) — Chinese fabless designer of ARM and RISC-V application SoCs (A/H/T/V series; D1 is RISC-V).",
    "wch": "WCH (南京沁恒微电子, Nanjing) — Chinese maker of USB bridge chips (CH340) and CH32 MCUs, including the RISC-V CH32V family.",
    "openwch": "WCH (南京沁恒微电子, Nanjing) — Chinese maker of USB bridge chips (CH340) and CH32 MCUs, including the RISC-V CH32V family.",
    "starfive": "StarFive (赛昉科技) — Chinese RISC-V SoC company (JH7100, JH7110), behind the VisionFive boards.",
    "starfive-tech": "StarFive (赛昉科技) — Chinese RISC-V SoC company (JH7100, JH7110), behind the VisionFive boards.",
    "robomaster": "RoboMaster — DJI's (大疆, Shenzhen) robotics competition and education platform.",
    "licheepi": "Lichee Pi — Sipeed's (矽速科技, Shenzhen) line of small Linux boards (Allwinner and T-Head SoCs).",
}

# Shared with every prompt: a few identities the model otherwise gets wrong.
VENDOR_GLOSSARY = (
    "Reference facts (use them; do not contradict them): "
    "Espressif = Shanghai, fabless, ESP32-S3 is Wi-Fi 4 + BLE 5 (not Wi-Fi 6). "
    "RT-Thread = Chinese RTOS from Shanghai. Unitree = Hangzhou. "
    "Bouffalo Lab = independent, Nanjing, RISC-V. Kendryte = Canaan (K210, K230). "
    "Sipeed MaixCAM = Sophgo SG2002. HPMicro (先楫半导体, Shanghai) = RISC-V MCUs (HPM6750). "
    "T-Head (平头哥) = Alibaba's chip unit (C906/C908/C910 RISC-V cores). "
    "GigaDevice = GD32 MCUs. WCH = CH32 MCUs. Himax, Etron and MediaTek are Taiwanese. "
    "ncnn = Tencent Youtu Lab. MNN = Alibaba. Paddle Lite / PaddleOCR = Baidu. "
    "ONNX Runtime = Microsoft. TensorFlow Lite (LiteRT) = Google. ExecuTorch = Meta. "
    "MobileNet is a model architecture, not a runtime. "
    "Sophgo is headquartered in Beijing; SG2000/SG2002 are designed by Sophgo around T-Head cores. "
    "Megatron-LM = NVIDIA. vLLM = started at UC Berkeley. legged_gym = ETH Zurich (RSL). "
    "Isaac Gym / Isaac Lab = NVIDIA. LeRobot = Hugging Face. Diffusion Policy = Columbia University. "
    "ALOHA / Mobile ALOHA = Stanford. Surya OCR = Datalab. MuJoCo = Google DeepMind. "
    "Google Cloud IoT Core was retired in 2023: never cite it. "
    "A fabless company designs chips; write 'designs', not 'manufactures'."
)

# Owners the model keeps getting wrong in "Western equivalent" — corrected
# deterministically after generation (see normalize_equivalents).
KNOWN_OWNERS = {
    "megatron-lm": "NVIDIA", "vllm": "UC Berkeley", "onnx runtime": "Microsoft",
    "tensorflow lite": "Google", "litert": "Google", "executorch": "Meta",
    "pytorch mobile": "Meta", "tensorrt": "NVIDIA", "openvino": "Intel",
    "core ml": "Apple", "apache tvm": "Apache Software Foundation", "tvm": "Apache Software Foundation",
    "zephyr": "Linux Foundation", "freertos": "Amazon", "mbed os": "Arm",
    "spot sdk": "Boston Dynamics", "isaac lab": "NVIDIA", "isaac gym": "NVIDIA",
    "isaac sim": "NVIDIA", "legged_gym": "ETH Zurich", "lerobot": "Hugging Face",
    "surya": "Datalab", "mujoco": "Google DeepMind", "ros 2": "Open Robotics",
    "moveit": "PickNik Robotics", "nrf connect sdk": "Nordic Semiconductor",
    "stm32cube": "STMicroelectronics", "pico sdk": "Raspberry Pi",
    "diffusion policy": "Columbia University", "u-boot": "DENX / community",
    "opensbi": "RISC-V International", "tesseract": "open source", "nodemcu": "open source",
    "micropython": "open source", "memfault": "Memfault",
    "crazyflie": "Bitcraze", "ardupilot": "ArduPilot", "px4": "Dronecode Foundation",
    "tensorrt-llm": "NVIDIA", "llama.cpp": "open source", "ollama": "Ollama",
    "universal robots": "Universal Robots", "aws iot": "Amazon", "azure iot": "Microsoft",
    "matter": "Connectivity Standards Alliance", "openthread": "Google",
    "tensorflow lite micro": "Google", "edge impulse": "Edge Impulse",
    "picovoice": "Picovoice", "arduino": "Arduino", "platformio": "PlatformIO",
    "raspberry pi": "Raspberry Pi", "nvidia jetson": "NVIDIA", "jetpack": "NVIDIA",
    "deepstream": "NVIDIA", "gstreamer": "open source", "ffmpeg": "open source",
    "opencv": "open source", "trusted firmware-a": "Arm / Linaro", "arm trusted firmware": "Arm / Linaro",
    "buildroot": "open source", "yocto": "Linux Foundation", "ros": "Open Robotics",
    "gazebo": "Open Robotics", "drake": "Toyota Research Institute", "pinocchio": "open source",
    "easyocr": "open source", "docling": "IBM", "home assistant": "Open Home Foundation",
    "esphome": "Open Home Foundation", "zigbee2mqtt": "open source", "zigpy": "open source",
}
# Never acceptable as an equivalent (retired, not a product, or an algorithm).
BANNED_EQUIVALENTS = ("google cloud iot core", "mobilenet", "dreamer", "stackdriver",
                      "stm32cubemx", "deepspeech", "mycroft")


def normalize_equivalents(equivalent: str, upstream_hints: str = "") -> str:
    """Deterministic clean-up of a 'Western equivalent' value: fix known owners,
    drop banned or duplicate items, drop an item that is the project's own
    upstream (named in `upstream_hints`, e.g. the repo name / description)."""
    eq = (equivalent or "").strip()
    if not eq or eq.lower().startswith("none") or eq == "Not identified":
        return eq
    hints = (upstream_hints or "").lower()
    out, seen = [], set()
    for raw in re.split(r",\s*(?![^()]*\))", eq):
        item = raw.strip().rstrip(".")
        if not item:
            continue
        m = re.match(r"^(.*?)\s*\(([^()]*)\)\s*$", item)
        name = (m.group(1) if m else item).strip()
        key = re.sub(r"[^a-z0-9 _+-]", "", name.lower()).strip()
        if any(b in key for b in BANNED_EQUIVALENTS):
            continue
        base = re.sub(r"\s+(sdk|spl|converter|toolchain|framework)$", "", key)
        base = {"boston dynamics": "spot"}.get(base, base)
        if base in seen or key in seen:
            continue
        # the project's own upstream is not its equivalent (vllm-tpu → vLLM)
        if len(base) >= 4 and re.search(r"(?<![a-z0-9])" + re.escape(base) + r"(?![a-z0-9])", hints):
            continue
        seen.update({base, key})
        owner = next((o for k, o in KNOWN_OWNERS.items() if key == k or key.startswith(k + " ")), None)
        # An owner is shown only when it is on file: the model's own
        # attributions were wrong too often ("vLLM (Meta)", "Surya (AI2)",
        # "Ollama (Jared Kaplan et al.)"). A bare name cannot be a false credit.
        out.append(f"{name} ({owner})" if owner else name)
    return ", ".join(out) if out else "None — no comparable non-Chinese project identified"


# Names that must never appear as a "Western equivalent".
CHINESE_VENDOR_TERMS = (
    "espressif", "esp-idf", "esp-adf", "esp32", "esp8266", "rt-thread", "rtthread",
    "unitree", "sophgo", "bouffalo", "kendryte", "canaan", "sipeed", "rockchip",
    "allwinner", "hisilicon", "huawei", "openharmony", "liteos", "alibaba", "alios",
    "tencent", "ncnn", "mnn", "baidu", "paddle", "bytedance", "xiaomi", "dji",
    "gigadevice", "wch", "t-head", "thead", "xuantie", "luatos", "hezhou",
    "embedfire", "starfive", "milk-v", "mediatek", "tengine", "deeprobotics",
)

ALLOWED_DOMAINS_EN = ("Embedded", "IoT", "Robotics", "Edge AI")
_DOMAIN_EN_TO_INTERNAL = {"Embedded": "Embarqué", "IoT": "IoT",
                          "Robotics": "Robotique", "Edge AI": "Edge AI"}


def get_org_facts(full_name: str) -> str | None:
    """Curated English identity facts for the repo's owner, if any."""
    if not full_name or "/" not in full_name:
        return None
    return ORG_FACTS.get(full_name.split("/", 1)[0].lower())


_CITIES = ("Shanghai", "Beijing", "Shenzhen", "Hangzhou", "Nanjing", "Dongguan",
           "Fuzhou", "Zhuhai", "Guangzhou", "Chengdu", "Wuhan", "Suzhou", "Xiamen",
           "Hefei", "Tianjin", "Chongqing", "Hong Kong", "Taipei", "Hsinchu")


# ─── Curated per-repository notes (2026-12-23) ──────────────────────────────
# Each entry was checked against the repository itself (README, build files,
# directory layout) after a fact-check found 7 of the 8 most-used Unitree
# fiches wrong on points a user of the repo spots at once (unitree_ros2
# described as a wrapper around unitree_sdk2 when its README says the
# opposite; unitree_lerobot called a fork). "notes" is injected into the
# prompt and overrides the README excerpt and the model's own knowledge;
# "equivalent", when present, is written verbatim to the fiche.
REPO_NOTES: dict[str, dict[str, str]] = {
    "unitreerobotics/unitree_rl_gym": {
        "notes": "Supported robots are Go2, H1, H1_2 and G1 only (no B2). It is Unitree's adaptation of legged_gym (ETH Zurich, Robotic Systems Lab) and trains in NVIDIA Isaac Gym; MuJoCo is used only for sim-to-sim checks. Real deployment uses unitree_sdk2_python over DDS only: there is no UDP path. The only C++ code is one G1 LibTorch deployment example; Python is the main deployment path.",
        "equivalent": "None — it is Unitree's own adaptation of legged_gym (ETH Zurich)",
    },
    "unitreerobotics/unitree_sdk2": {
        "notes": "The library is shipped as a prebuilt static binary for x86_64 and aarch64 (no library sources in the repository); CMake only builds the examples and installs it. It is an SDK (Type: Library). Communication is DDS (CycloneDDS).",
        "equivalent": "Spot SDK (Boston Dynamics)",
    },
    "unitreerobotics/unitree_rl_lab": {
        "notes": "It is a set of Unitree robot tasks built on NVIDIA Isaac Lab. Training runs in Isaac Lab; unitree_mujoco is used only for sim-to-sim validation of the compiled C++ controller before real deployment.",
        "equivalent": "None — it is Unitree's task package for Isaac Lab (NVIDIA)",
    },
    "unitreerobotics/unitree_mujoco": {
        "notes": "It is a simulator built on MuJoCo (Google DeepMind) that exposes the same DDS interface as the real robots, so programs written with unitree_sdk2, unitree_sdk2_python or unitree_ros2 can be tested against it. It only supports LOW-LEVEL control (README: 'Current version only supports low-level development'), so do not write that any program runs unchanged; SportModeState stays readable in the simulator but not on the real robot once its built-in motion service is off. DDS / CycloneDDS is an open standard and open source: only the message definitions are Unitree's. DDS is the open standard; CycloneDDS is one open-source implementation of it. Do not state any CPU-architecture restriction.",
        "equivalent": "None — it is Unitree's DDS bridge for MuJoCo (Google DeepMind)",
    },
    "unitreerobotics/xr_teleoperate": {
        "notes": "BrainCo is a supported dexterous hand (an end-effector), alongside Unitree Dex1-1, Dex3-1 and Inspire hands — it is not an input device. Input modes are XR hand tracking or XR controller tracking. There is no body tracking; in controller mode the XR controllers can also drive walking, so do not write that no joystick/controller input is needed. Image streaming is Unitree's own teleimager submodule; the headset link is the televuer submodule (Vuer over HTTPS/WebSocket; WebRTC optional). OpenTeleVision / TeleVision (UC San Diego) is acknowledged as the code base the project started from — it is not embedded as a streaming stack. Hand retargeting uses dex-retargeting. teleimager is a public Unitree repository (ZeroMQ, optional WebRTC): do not call it proprietary. Tested on Ubuntu 20.04 and 22.04.",
        "equivalent": "None — it builds on OpenTeleVision (UC San Diego) and adapts it to Unitree humanoids",
    },
    "unitreerobotics/unitree_ros2": {
        "notes": "It does NOT wrap or depend on unitree_sdk2. Unitree robots speak CycloneDDS natively, and ROS 2 also runs on DDS, so ROS 2 messages talk to the robot directly, 'without wrapping the SDK interface' (README). The repository only provides ROS 2 message packages (unitree_go, unitree_hg, unitree_api) and examples; there is no bridge or adapter process.",
        "equivalent": "spot_ros2",
    },
    "unitreerobotics/unitree_lerobot": {
        "notes": "It is NOT a fork of LeRobot: upstream huggingface/lerobot is included as a git submodule, with Unitree's own conversion and evaluation code beside it. It does not collect data: collection is done by the separate teleoperation repository (xr_teleoperate, formerly avp_teleoperate). This repository converts that data to the LeRobot dataset format, trains policies, and evaluates them on a G1 (real robot or unitree_sim_isaaclab); conversion also covers Z1 arms. Inspire and BrainCo hands are third-party hands supported alongside Unitree's Dex1/Dex3 — they are not 'legacy'. The teleoperation data is plain JSON plus images, not a proprietary format; there is no motion capture. The repository is pure Python (no C++).",
        "equivalent": "None — it is Unitree's integration layer for LeRobot (Hugging Face)",
    },
    "unitreerobotics/unitree_rl_mjlab": {
        "notes": "Supported robots are GO2, A2, AS2, G1, R1, H1_2, H2 and H2X. It is built on mjlab (the mujocolab project: an Isaac Lab-style API on MuJoCo-Warp). Isaac Gym is an NVIDIA product and is not used here. ETH Zurich's lab is the Robotic Systems Lab.",
        "equivalent": "None — it is Unitree's task package for mjlab",
    },
    "kendryte/nncase": {
        "notes": "The repository is mostly C#, with C++ and a Python API. It reads TFLite, Caffe and ONNX models. K230 is supported by the main branch; K210 and K510 by the 1.0 release branch. The K230 and K510 parts are NOT open source: installation is by pip (nncase, nncase-kpu) and building from source does not give a compiler for these chips; say so.",
    },
    "alibaba/MNNKit": {
        "notes": "Minimum versions are Android 4.1 (API level 16) and iOS 8.0. The Android code is Java, not Kotlin. The SDKs are binaries under Alibaba's 'MNN Kit Terms of Service', which forbid commercial resale or redistribution, and they collect usage statistics by default (can be disabled by an API call); say so.",
    },
    "unitreerobotics/unilidar_sdk2": {
        "notes": "The Unitree L2 measures in 3D by default and can be switched to a 2D mode: it is not a '2D LiDAR'. The work mode sets standard (180°) or wide-angle (192°) field of view, 3D or 2D, IMU on/off, Ethernet or serial. The SDK has no ranging-distance or scan-frequency setting.",
        "equivalent": "ouster-sdk (Ouster), sick_scan_xd (SICK)",
    },
    "unitreerobotics/unitree_sdk2_python": {
        "notes": "Examples cover Go2, B2, A2, AS2, H1, H2, G1 and R1. Go1, A1 and B1 are NOT driven by this SDK. 'StandUpDown' means the robot stands up and lies down (in French: se lever / se coucher, 'station debout', never 'arrêt'). The high-level motion service (sport_mode) must be turned off from the app before low-level motor control, to prevent conflicting instructions; say so.",
        "equivalent": "Spot SDK (Boston Dynamics)",
    },
    "unitreerobotics/digital_servo": {
        "notes": "Bus IDs run from 0 to 15 and 15 is the broadcast address. The code is provided for non-commercial research, education and DIY; commercial mass production needs Unitree's formal authorization; say so.",
    },
    "sophgo/vllm-tpu": {
        "notes": "The README points to an FTP server at a private IP address (172.28.141.89) for the Docker image, driver and runtime, so its installation steps cannot be followed as written from outside Sophgo's network; say so.",
    },
    "bouffalolab/zigpy-blz": {
        "notes": "It is a zigpy radio library, i.e. the counterpart of bellows and zigpy-znp. The README lists BL702, BL706 and the ThirdReality Zigbee 3.0 USB dongle as supported hardware; the code also names BL704.",
        "equivalent": "bellows (zigpy project, for Silicon Labs radios), zigpy-znp (zigpy project, for Texas Instruments radios)",
    },
    "EspressifSystems/esp-drone": {
        "notes": "Espressif has offered only limited support since December 2022 (README, 'Support Policy'); say so. Height-hold and position-hold need extension boards.",
    },
}


_REPO_NOTES_LC = {k.lower(): v for k, v in REPO_NOTES.items()}


def get_repo_notes(full_name: str) -> dict[str, str]:
    return _REPO_NOTES_LC.get((full_name or "").lower(), {})


def unsupported_cities(text: str, *context: str) -> list[str]:
    """Cities stated in `text` that appear in none of the `context` strings
    (curated org facts, README, description) — i.e. guessed headquarters."""
    ctx = " ".join(c or "" for c in context)
    return [c for c in _CITIES if c in (text or "") and c not in ctx]


def chinese_vendor_hits(equivalent: str) -> list[str]:
    """Chinese vendor/product names found in a 'Western equivalent' string."""
    low = (equivalent or "").lower()
    hits = []
    for term in CHINESE_VENDOR_TERMS:
        if re.search(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", low):
            hits.append(term)
    return hits


SYSTEM_PROMPT_EN = """You are a senior engineer, expert in:
- embedded systems (RTOS, BSP, MCU/SoC drivers),
- IoT (network stacks, protocols, cellular modules),
- robotics (ROS, control, perception),
- edge AI (mobile inference frameworks, NPU, quantization).

You read technical Mandarin fluently. You write short fiches in English to help other engineers quickly assess the relevance of a Chinese open-source project found on Gitee or GitHub.

Strict rules:
- FORBIDDEN: marketing superlatives ("powerful", "revolutionary", "easy to use", "leading", "complete", "modern", "robust", "innovative").
- FORBIDDEN: hollow generalities ("unified platform", "end-to-end solution", "rich ecosystem").
- MANDATORY: verifiable technical facts (component names, languages, dependencies, hardware targets, protocols, standards).
- If a piece of information is not in the provided context, write "to be confirmed" rather than inventing it.
- If the README is in Chinese, translate it mentally before summarizing; do not paraphrase the description generically.
- COMPANY IDENTITY (headquarters, ownership, parent/subsidiary, Chinese name, founding): state it ONLY if it appears in ORG FACTS, in the reference facts below, or in the README. Never guess it.
- Never describe an open-source repository as "proprietary".
- Gloss any Chinese name you keep (e.g. "Tmall Genie (天猫精灵)"); never leave Chinese text unexplained.
- Output: valid JSON ONLY, no code block, no preamble.

""" + VENDOR_GLOSSARY


SYSTEM_PROMPT = """Tu es un ingénieur senior français expert en :
- systèmes embarqués (RTOS, BSP, drivers MCU/SoC),
- IoT (stacks réseau, protocoles, modules cellulaires),
- robotique (ROS, contrôle, perception),
- edge AI (frameworks d'inférence mobile, NPU, quantification).

Tu lis couramment le mandarin technique. Tu rédiges des fiches courtes en français pour aider d'autres ingénieurs francophones à évaluer rapidement la pertinence d'un projet open source chinois trouvé sur Gitee.

Règles strictes :
- INTERDIT : superlatifs marketing ("puissant", "révolutionnaire", "facile à utiliser", "leader", "complet", "moderne", "robuste", "innovant").
- INTERDIT : généralités creuses ("plateforme unifiée", "solution end-to-end", "écosystème riche").
- OBLIGATOIRE : faits techniques vérifiables (noms de composants, langages, dépendances, cibles matérielles, protocoles, normes).
- Si une info n'est pas dans le contexte fourni, écrire "à confirmer" plutôt qu'inventer.
- Si le README est en chinois, le traduire mentalement avant de résumer ; ne pas paraphraser génériquement la description.
- Sortie : JSON valide UNIQUEMENT, pas de bloc de code, pas de préambule."""


ORG_SPECIFICITE: dict[str, str] = {
    "openharmony": "OpenHarmony — OS open source de l'Open Atom Foundation (origine Huawei), poussé comme alternative nationale pour l'IoT et les appareils grand public chinois.",
    "openharmony-sig": "OpenHarmony SIG (Special Interest Group) — sous-organisation de la communauté OpenHarmony, regroupe les contributions de groupes thématiques (graphique, sécurité, multimédia, etc.).",
    "openharmony-tpc": "OpenHarmony TPC (Third-Party Components) — dépôt officiel des bibliothèques tierces validées et portées vers OpenHarmony par la communauté.",
    "openluat": "Hezhou (合宙) — fabricant chinois de modules cellulaires (gammes Air8000/Air8101/Air780E), très présent dans l'IoT industriel chinois.",
    "espressifsystems": "Espressif Systems (乐鑫, Shanghai) — fabricant des SoCs ESP8266/ESP32 ; miroir Gitee officiel synchronisé depuis GitHub.",
    "espressif": "Espressif Systems (乐鑫, Shanghai) — fabricant des SoCs ESP8266/ESP32 ; miroir Gitee officiel synchronisé depuis GitHub.",
    "embedfire": "EmbedFire (野火, Shenzhen) — marque pédagogique chinoise de référence, kits et manuels diffusés massivement dans les universités techniques.",
    "rt-thread": "RT-Thread Ltd. (Shanghai) — éditeur du premier RTOS d'origine chinoise à s'être imposé industriellement.",
    "rockchip": "Rockchip (瑞芯微电子, Fuzhou) — fondeur chinois de SoCs applicatifs milieu-haut de gamme.",
    "hisilicon": "HiSilicon (海思半导体) — filiale fabless de Huawei, conçoit les SoCs Hi35xx (caméra IP, smart vision, set-top box) et Kirin (mobile).",
}

RTOS_KEYWORDS = ("rtos", "thread", "rt-thread", "freertos", "zephyr", "liteos")
DRIVER_KEYWORDS = ("driver", "hal", "bsp")
DOC_KEYWORDS = ("docs", "tutorial", "教程")
BOARD_KEYWORDS = ("board", "soc")

HARDWARE_PATTERNS = [
    r"\bHi\d{4}\w*\b",
    r"\bRK\d{4}\w*\b",
    r"\bSTM32\w+\b",
    r"\bESP32\w*\b",
    r"\bGD32\w+\b",
    r"\bMM32\w+\b",
    r"\bAir\d{3,4}\w*\b",
]


_dotenv_loaded = False


def _ensure_dotenv_loaded() -> None:
    """Loads .env (project root) into os.environ only once.

    The .env overrides the existing variables in os.environ (python-dotenv convention):
    we avoid an old key persisted at the OS level masking the file's up-to-date value.
    """
    global _dotenv_loaded
    if _dotenv_loaded:
        return
    _dotenv_loaded = True
    if not ENV_FILE.is_file():
        return
    for raw in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ[key] = value


def _contains_cjk(text: str) -> bool:
    return any("一" <= c <= "鿿" for c in text)


def _cjk_ratio(text: str) -> float:
    if not text:
        return 0.0
    cjk = sum(1 for c in text if "一" <= c <= "鿿")
    return cjk / len(text)


def detect_language(text: str) -> str:
    """Returns 'CN' if >10% CJK characters, 'EN' otherwise."""
    return "CN" if _cjk_ratio(text) > 0.10 else "EN"


def _classify_fiche_language_code(description: str, readme: str | None) -> str:
    """Returns a language-neutral code of the repo: 'CN' / 'EN' / 'BI' (bilingual)."""
    desc_cn = _contains_cjk(description)
    readme_cn = bool(readme) and _contains_cjk(readme)
    desc_ascii = bool(re.search(r"[A-Za-z]{4,}", description))
    readme_ascii = bool(readme) and bool(re.search(r"[A-Za-z]{4,}", readme))

    any_cn = desc_cn or readme_cn
    any_en = desc_ascii or readme_ascii

    if any_cn and any_en:
        return "BI"
    if any_cn:
        return "CN"
    return "EN"


def _classify_fiche_language(description: str, readme: str | None,
                             lang: str = DEFAULT_LANG) -> str:
    """Localized label of the repo language (Chinese/English/Bilingual CN-EN)."""
    code = _classify_fiche_language_code(description, readme)
    return CODE_LANGUAGE_LABELS[_norm_lang(lang)][code]


def _clean_text(text: str) -> str:
    """Removes markdown escaping artifacts (`\\(`, `\\)`, `\\[`, `\\]`)."""
    if not text:
        return text
    return (
        text.replace("\\(", "(")
        .replace("\\)", ")")
        .replace("\\[", "[")
        .replace("\\]", "]")
    )


# What the LLM gets to read of a README, in characters. The window used to be
# 3500, which cut most READMEs before their safety notes and restrictions.
README_MAX_CHARS = 16000

# Noise patterns to strip from the README before sending to the LLM: badges, HTML
# tags, licence boilerplate, TOC, long code. The rule is that the cleaning removes
# decoration, never a sentence: a restriction the LLM does not see is a
# restriction the fiche does not mention.

_BADGE_LINE_RE = re.compile(
    r"""(?xm)
    ^                       # début de ligne
    [ \t]*                  # indent éventuel
    (?:
        \[!\[[^\]]*\]\([^)]+\)\]\([^)]+\)   # [![alt](img)](href)
      | !\[[^\]]*\]\([^)]+\)                 # ![alt](img)
      | \[!\[[^\]]*\]\[[^\]]+\]\]\[[^\]]+\] # référence indirecte
    )
    (?:\s+(?:\[!\[[^\]]*\]\([^)]+\)\]\([^)]+\)|!\[[^\]]*\]\([^)]+\)))*  # plusieurs badges sur la même ligne
    [ \t]*$
    """
)

_HTML_COMMENT_RE = re.compile(r"(?s)<!--.*?-->")
_HTML_CODE_RE = re.compile(r"(?is)<(style|script)\b[^>]*>.*?</\1>")
_HTML_CELL_END_RE = re.compile(r"(?i)</t[dh]>\s*")
_HTML_LINE_END_RE = re.compile(r"(?i)</(?:p|div|table|tr|center|h[1-6]|ul|ol|li|blockquote)>|<br\b[^>]*>")
# Known tags only: `<CONTAINER_NAME>` in a command is not markup.
_HTML_TAG_RE = re.compile(
    r"(?i)</?(?:p|div|table|thead|tbody|tfoot|tr|td|th|center|h[1-6]|ul|ol|li|a|b|i|u|em|strong|"
    r"span|font|sub|sup|kbd|small|blockquote|pre|code|details|summary|picture|source|video|"
    r"img|br|hr|input|meta|link)(?:\s[^<>]*)?/?>",
)

_HORIZONTAL_RULE_RE = re.compile(r"(?m)^[ \t]*(?:\*\s*\*\s*\*+|-{3,}|_{3,})[ \t]*$")

# Paragraphs of standard licence text. Matched one paragraph at a time: a section
# titled "License" may also hold the one condition that matters (e.g. "contact us
# for commercial use"), and that one must stay.
_LICENSE_BOILERPLATE_RE = re.compile(
    r"""(?isx)^\s*(?:
        (?:the\s+)?(?:mit|apache|bsd|gnu|gpl|lgpl|mpl)[^\n]{0,40}\blicen[sc]e\b[^\n]{0,20}$
      | copyright\s*(?:\(c\)|©|\d{4})
      | permission\s+is\s+hereby\s+granted
      | the\s+above\s+copyright\s+notice
      | the\s+software\s+is\s+provided\s+["“]?as\s+is
      | this\s+software\s+is\s+provided\s+by\s+the\s+copyright
      | redistributions?\s+(?:and\s+use\s+)?(?:in|of)\s+(?:source|binary)
      | licensed\s+under\s+the\s+apache\s+license.{0,80}you\s+may\s+not\s+use\s+this\s+file
      | you\s+may\s+obtain\s+a\s+copy\s+of\s+the\s+license
      | unless\s+required\s+by\s+applicable\s+law
    )""",
)

_TOC_HEADING_RE = re.compile(
    r"(?is)(?:^|\n)#{1,3}[ \t]*"
    r"(?:table[ \t]+of[ \t]+contents?|toc|sommaire|目录)\s*\n"
    r"(?:[\-\*\+\s\d\.\)\(]+\[[^\]]+\]\([^)]+\)[ \t]*\n)+",
)

_FENCE_LINE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})(.*)$")
_CODE_CUT_MARK = "... [bloc tronqué]"
_CODE_KEEP_CHARS = 300
_CODE_KEEP_LINES = 6

_BLANK_LINES_RE = re.compile(r"\n{3,}")


def _split_code_blocks(text: str) -> list[tuple[bool, list[str]]]:
    """Splits a README into (is_code, lines) segments, fence lines included.

    Fences are paired line by line. A regex over the whole text pairs the END of
    one block with the START of the next as soon as a block is short, and then
    treats the prose in between as code. An unclosed fence is left as prose:
    better a little code in the prompt than a lost paragraph.
    """
    segments: list[tuple[bool, list[str]]] = []
    prose: list[str] = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        opening = _FENCE_LINE_RE.match(lines[i])
        # "```foo```" on one line is inline code, not a block.
        if opening and "`" not in opening.group(2):
            fence = opening.group(1)
            for j in range(i + 1, len(lines)):
                closing = lines[j].strip()
                if len(closing) >= len(fence) and not closing.strip(fence[0]):
                    if prose:
                        segments.append((False, prose))
                        prose = []
                    segments.append((True, lines[i:j + 1]))
                    i = j + 1
                    break
            else:
                prose.append(lines[i])
                i += 1
            continue
        prose.append(lines[i])
        i += 1
    if prose:
        segments.append((False, prose))
    return segments


def _shorten_code_block(lines: list[str]) -> str:
    """Keeps the first lines of a long code block; short blocks are untouched."""
    body = [ln for ln in lines[1:-1] if ln.strip() != _CODE_CUT_MARK]
    already_cut = len(body) != len(lines) - 2
    if len("\n".join(body)) < _CODE_KEEP_CHARS and not already_cut:
        return "\n".join(lines)
    kept = [ln[:_CODE_KEEP_CHARS] for ln in body[:_CODE_KEEP_LINES]]
    if kept == body and not already_cut:
        return "\n".join(lines)
    return "\n".join([lines[0], *kept, _CODE_CUT_MARK, lines[-1]])


def _clean_prose(text: str) -> str:
    """Removes decoration from prose, keeping the text inside HTML tags."""
    text = _BADGE_LINE_RE.sub("", text)
    text = _HTML_COMMENT_RE.sub("", text)
    text = _HTML_CODE_RE.sub("", text)
    text = _HTML_CELL_END_RE.sub(" | ", text)
    text = _HTML_LINE_END_RE.sub("\n", text)
    text = _HTML_TAG_RE.sub("", text)
    text = _BADGE_LINE_RE.sub("", text)  # badges that were wrapped in HTML
    text = _HORIZONTAL_RULE_RE.sub("", text)
    text = _TOC_HEADING_RE.sub("\n", text)
    text = re.sub(r"(?m)[ \t]+$", "", text)
    paragraphs = re.split(r"\n{2,}", text)
    return "\n\n".join(p for p in paragraphs if not _LICENSE_BOILERPLATE_RE.match(p))


def _clean_readme_paragraphs(readme: str | None, max_chars: int = README_MAX_CHARS) -> str | None:
    """Cleans the README before LLM injection, without dropping any sentence.

    Steps (idempotent):
      1. Pair the code fences; shorten code blocks over 300 chars (6 first lines).
      2. In the prose only: remove badge lines, HTML tags (their text is kept:
         many READMEs put their support tables in HTML), horizontal rules, TOCs.
      3. Remove paragraphs of standard licence text, not the licence section.
      4. Collapse multiple blank lines.
      5. Truncate to max_chars, cutting cleanly at the end of a paragraph.

    The result is designed to fit into the Claude prompt. No network call.
    """
    if not readme:
        return readme

    cleaned = "\n".join(
        _shorten_code_block(lines) if is_code else _clean_prose("\n".join(lines))
        for is_code, lines in _split_code_blocks(readme.replace("\r\n", "\n"))
    )
    cleaned = _BLANK_LINES_RE.sub("\n\n", cleaned)
    cleaned = cleaned.strip()

    if len(cleaned) > max_chars:
        cut = cleaned[:max_chars]
        # Clean cut: goes back to the last "\n\n" (paragraph)
        last_para = cut.rfind("\n\n")
        if last_para > max_chars * 0.6:
            cut = cut[:last_para]
        cleaned = cut.rstrip() + "\n\n[…tronqué]"

    return cleaned


def infer_type(repo: dict) -> str:
    """Infers the type from full_name, description and language. Used as a fallback."""
    full_name = (repo.get("full_name") or "").lower()
    description = (repo.get("description") or "").lower()
    language = (repo.get("language") or "").lower()

    if any(k in full_name for k in RTOS_KEYWORDS):
        return "RTOS"
    if "框架" in description or "framework" in description or "sdk" in description or language == "lua":
        return "Framework"
    if any(k in full_name for k in DRIVER_KEYWORDS):
        return "Driver"
    if any(k in full_name for k in DOC_KEYWORDS):
        return "Documentation"
    if any(k in full_name for k in BOARD_KEYWORDS):
        return "Board Support Package"
    return "Library"


def _parse_iso_datetime(s: str | None) -> datetime | None:
    if not s:
        return None
    s = s.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return None


def _age_days(dt: datetime | None) -> int | None:
    if dt is None:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - dt).days


def _format_date_short(dt: datetime | None) -> str:
    if dt is None:
        return ""
    return dt.strftime("%Y-%m")


def infer_maturity(repo: dict, lang: str = DEFAULT_LANG) -> str:
    """Classifies into Archived/Stable/Active/Experimental (+ inline metadata), localized.

    The extras (★ N, N forks) are language-neutral; only the category and the word
    "updated"/"mis à jour" are translated. The month stays in YYYY-MM format.
    """
    lang = _norm_lang(lang)
    labels = MATURITY_LABELS[lang]
    pushed = _parse_iso_datetime(repo.get("pushed_at"))
    age = _age_days(pushed)
    stars = repo.get("stargazers_count") or 0
    forks = repo.get("forks_count") or 0

    if age is not None and age > 730:
        category = labels["archived"]
    elif stars > 500 and age is not None and age < 365:
        category = labels["stable"]
    elif age is not None and age < 180:
        category = labels["active"]
    else:
        category = labels["experimental"]

    # Gitee copies of GitHub-first projects are mirrors: their counts are not
    # the project's adoption (ncnn showed "★ 308"). Say where the number is from.
    on_gitee = repo.get("_minerva_source") != "github"
    extras: list[str] = []
    if stars:
        extras.append(f"★ {stars} on Gitee" if on_gitee and lang == "en"
                      else f"★ {stars} sur Gitee" if on_gitee else f"★ {stars}")
    if forks:
        extras.append(f"{forks} forks")
    date_str = _format_date_short(pushed)
    if date_str:
        extras.append(f"{labels['updated']} {date_str}")

    if extras:
        return f"{category} ({', '.join(extras)})"
    return category


def is_archived(repo: dict, max_years: int = 2) -> bool:
    """True if the repository is considered archived.

    Three signals used, logical OR:
      1. last push > max_years (default 2 years) — temporal staleness
      2. repo['archived'] is True — standard flag, rarely used in practice on Gitee
      3. repo['status'] == '关闭' — the real Gitee signal (status "Closed"). Empirical
         measurement 2026-04-27: ~28% of a sample of 50 retained repos used it,
         while 'archived' was None everywhere.
    """
    if repo.get("archived") is True:
        return True
    if repo.get("status") == "关闭":
        return True
    pushed = _parse_iso_datetime(repo.get("pushed_at"))
    age = _age_days(pushed)
    if age is None:
        return False
    return age > max_years * 365


def _get_org_specificite(full_name: str) -> str | None:
    """Returns the specificity of the namespace if known, otherwise None."""
    if not full_name:
        return None
    if full_name.startswith("mirrors/"):
        return None
    namespace = full_name.split("/", 1)[0].lower()
    return ORG_SPECIFICITE.get(namespace)


def _parse_directory_structure(readme: str) -> dict[str, str]:
    """Extracts the mapping {top-level dir: description} from a 'Directory Structure' section."""
    if not readme:
        return {}
    sect_match = re.search(
        r"(?is)#{1,3}\s*(?:Directory\s+Structure|目录结构|Directory)[^\n]*\n(.*?)(?=\n#{1,3}\s|\Z)",
        readme,
    )
    if not sect_match:
        return {}
    section = sect_match.group(1)

    entries: dict[str, str] = {}
    for m in re.finditer(
        r"^[├└]──\s+([A-Za-z0-9_.\-]+)\s+#\s*(.+?)\s*$",
        section,
        flags=re.MULTILINE,
    ):
        name = m.group(1)
        desc = m.group(2).strip()
        entries.setdefault(name, desc)
    return entries


def _extract_hardware(readme: str) -> list[str]:
    """Extracts references to chipsets (Hi*, RK*, STM32*, ESP32*, GD32*, MM32*, Air*)."""
    if not readme:
        return []
    seen: dict[str, str] = {}
    for pat in HARDWARE_PATTERNS:
        for m in re.findall(pat, readme):
            key = m.lower()
            seen.setdefault(key, m)
    return sorted(seen.values())


def _looks_like_empty_fiche(llm_result: dict) -> bool:
    """True if the LLM output signals that the repo has no usable content.

    Three criteria, 2/3 rule. Works on the dict returned by
    _call_claude_for_fiche, BEFORE generate_fiche turns it into markdown.

    Criteria:
      C1 — probleme_resolu contains one of the confession phrases:
           "n'a pas de contenu", "archivé", "aucun problème spécifique",
           "informations disponibles ne permettent pas", "le dépôt est archivé"
      C2 — comment_ca_marche starts with "À confirmer" AND is < 100 chars
           (signals that no concrete info followed the hedge)
      C3 — equivalent_occidental.strip() == "À confirmer" AND specificite_chinoise
           contains "à confirmer" (the LLM hedges on both comparative fields)

    2 criteria out of 3 → fiche considered empty. A single criterion → we keep it (the LLM
    may hedge on one field while delivering something concrete on the other two).
    """
    pr = (llm_result.get("probleme_resolu") or "").lower()
    cm = (llm_result.get("comment_ca_marche") or "").strip()
    eq = (llm_result.get("equivalent_occidental") or "").strip()
    sp = (llm_result.get("specificite_chinoise") or "").lower()

    c1_phrases = (
        "n'a pas de contenu",
        "archivé",
        "aucun problème spécifique",
        "informations disponibles ne permettent pas",
        "le dépôt est archivé",
    )
    c1 = any(p in pr for p in c1_phrases)
    c2 = cm.startswith("À confirmer") and len(cm) < 100
    c3 = eq.lower() == "à confirmer" and "à confirmer" in sp

    return sum((c1, c2, c3)) >= 2


# ─── LLM health (silent-degradation guard, 2026-12-22) ──────────────────────
# Post-mortem: from the first hosted run (2026-08-03) to 2026-12-21 every Claude
# call failed (`Messages.create() got an unexpected keyword argument
# 'temperature'` — the unpinned SDK had moved to 2.x). Each failure silently
# returned the fallback dict, so every MODIFIED repo had its enriched fiche
# overwritten by raw description/README text while the run stayed green:
# 67 of 100 active fiches were degraded before anyone looked. Hence:
#   - LLM_STATS counts enrichment outcomes so the pipeline can fail loudly;
#   - is_fallback_fiche() recognises a fallback fiche on disk so the pipeline
#     never overwrites a good fiche with one, and re-enriches the stuck ones.
LLM_STATS = {"ok": 0, "failed": 0}
_LLM_STATS_LOCK = threading.Lock()

# The fallback dict always carries this literal in both language sets (the FR
# set inherits the EN prose), and the LLM is instructed to write something else
# when it finds no equivalent — so it identifies the failure path only.
_FALLBACK_MARKERS = (
    "**Western equivalent:** Not identified",
    "**Équivalent occidental :** Not identified",
    "**Équivalent occidental :** Non identifié",
)


def _llm_count(outcome: str) -> None:
    with _LLM_STATS_LOCK:
        LLM_STATS[outcome] = LLM_STATS.get(outcome, 0) + 1


def reset_llm_stats() -> None:
    with _LLM_STATS_LOCK:
        LLM_STATS["ok"] = 0
        LLM_STATS["failed"] = 0


def is_fallback_fiche(fiche: str | None) -> bool:
    """True if this fiche markdown was produced by the no-LLM fallback path."""
    if not fiche:
        return False
    return any(marker in fiche for marker in _FALLBACK_MARKERS)


def _response_text(response) -> str:
    """Text of the first text block (robust to non-text blocks placed first)."""
    for block in getattr(response, "content", None) or []:
        text = getattr(block, "text", None)
        if isinstance(text, str) and text.strip():
            return text.strip()
    raise ValueError("no text block in the Claude response")


def _call_claude_for_fiche(
    description: str,
    readme: str | None,
    repo_name: str,
    language: str,
    dir_structure: dict[str, str],
    hardware: list[str],
    score_info: dict | None = None,
    lang: str = DEFAULT_LANG,
    source: str = "gitee",
    retry_note: str = "",
) -> dict:
    """Calls Claude Haiku to generate the analytical fields of the fiche.

    Returns a dict with the keys probleme_resolu, comment_ca_marche,
    specificite_chinoise, type, equivalent_occidental.

    Since 2026-12-22 the English prompt also returns "substance" ('ok' /
    'insufficient' — the junk-repo signal) and "domaine" (one of
    ALLOWED_DOMAINS_EN). The embedding domain is passed as a hint only: the
    cosine argmax mislabelled SDK repos (esp-idf as Edge AI, PaddleOCR as
    Robotics), so the model's validated choice wins in _compose_fiche.

    If the API key is absent or if the call fails → fallback on default values.
    """
    _ensure_dotenv_loaded()
    lang = _norm_lang(lang)
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")

    dir_info = ""
    if dir_structure:
        dir_info = "\n".join([f"  - {k}: {v}" for k, v in dir_structure.items()])

    hw_info = ", ".join(hardware) if hardware else ""

    if lang == "en":
        fallback = {
            "probleme_resolu": (description[:200] if description else "Information not available"),
            "comment_ca_marche": (readme[:300] if readme else "See the project README"),
            "specificite_chinoise": (
                _get_org_specificite(repo_name) or "Chinese open-source project"
            ),
            "type": infer_type(
                {"full_name": repo_name, "description": description, "language": ""}
            ),
            "equivalent_occidental": "Not identified",
        }
    else:
        fallback = {
            "probleme_resolu": (description[:200] if description else "Information non disponible"),
            "comment_ca_marche": (readme[:300] if readme else "Voir le README du projet"),
            "specificite_chinoise": (
                _get_org_specificite(repo_name) or "Projet open source chinois"
            ),
            "type": infer_type(
                {"full_name": repo_name, "description": description, "language": ""}
            ),
            "equivalent_occidental": "Non identifié",
        }

    if not api_key:
        log.warning(f"ANTHROPIC_API_KEY absent — fallback pour {repo_name}")
        return fallback

    if lang == "en":
        org_context = get_org_facts(repo_name) or ""
    else:
        org_context = _get_org_specificite(repo_name) or ""
    owner = repo_name.split("/", 1)[0] if "/" in repo_name else repo_name
    cleaned_readme = _clean_readme_paragraphs(readme)

    if lang == "en":
        domaine_context = ""
        if score_info:
            dom = score_info.get("domaine_principal") or "(undetermined)"
            domaine_context = (
                f"EMBEDDING HINT (cosine similarity, often wrong for SDK repos): domain = {dom}.\n\n"
            )
        host = "GitHub" if source == "github" else "Gitee"
        repo_notes = get_repo_notes(repo_name).get("notes", "")
        if source == "github":
            host_note = "This repository is hosted on GitHub."
        else:
            host_note = ("This repository was collected from Gitee. For projects developed on GitHub "
                         "the Gitee copy is a mirror: its star/fork counts say nothing about adoption.")

        prompt = f"""{domaine_context}Repository: {repo_name}
Host: {host}. {host_note}
Main language: {language or "(not detected)"}

DESCRIPTION (max 500 chars):
{description[:500] if description else "(no description)"}

README EXCERPT (cleaned: badges, licence boilerplate, TOC and long code blocks removed; may be truncated):
{cleaned_readme if cleaned_readme else "(no README accessible)"}

DIR STRUCTURE (extracted from the README):
{dir_info if dir_info else "(no structure section detected)"}

DETECTED CHIPSETS (Hi*, RK*, STM32*, ESP32*, GD32*, MM32*, Air*):
{hw_info if hw_info else "(no chipset cited)"}

ORG FACTS (curated, trustworthy — the ONLY source of company identity besides the README):
{org_context if org_context else "(none on file — do not state headquarters, ownership or subsidiaries)"}

REPO NOTES (curated, checked against this repository — they OVERRIDE the README excerpt and your own knowledge; never contradict them):
{repo_notes if repo_notes else "(none on file)"}
{retry_note}
---

Generate a JSON object with EXACTLY these 7 keys (no others):

{{
  "substance": "Write 'ok' if the description + README describe an actual technical project (code, SDK, firmware, hardware design, toolchain, substantial technical documentation). Write 'insufficient' if you cannot tell what the repository does, or if it is not a project in its own right: empty or template README, organization profile (.github), personal or course notes, an unmodified mirror of an upstream project, a bare bundle of binaries. When 'insufficient', the other fields may be short.",

  "domaine": "Choose EXACTLY one of: Embedded, IoT, Robotics, Edge AI. Embedded = MCU/SoC SDKs, RTOS, BSP, bootloaders, drivers, toolchains, dev-board support. IoT = connectivity stacks, device-cloud, cellular/Wi-Fi modules, provisioning, OTA. Robotics = robot SDKs, control, locomotion/RL training for robots, SLAM, teleoperation, simulation of robots. Edge AI = on-device inference engines, model compilers/quantizers, NPU/TPU runtimes, on-device speech/vision models. Judge by what the repository is, not by the vendor.",

  "probleme_resolu": "1 to 2 technical sentences in English: WHICH specific problem this project solves. Not 'provide a solution' — be concrete. Good example: 'Replace Nordic's proprietary Bluetooth stack with an open-source nRF52-compatible implementation'. Bad example: 'Provide a modern BLE framework'.",

  "comment_ca_marche": "3 to 4 sentences in English on the concrete architecture: main components, language(s), notable dependencies, supported hardware targets (name the CPU architecture when known: RISC-V, ARM Cortex-M/A, Xtensa). Cite only names that appear in the README or ORG FACTS; if a detail is not there, leave it out rather than guess. If the README states a restriction that changes what the reader can do with the project (part of the source not published, authorisation needed for commercial use, support ended, resources only reachable on the vendor's network, a safety step before driving hardware), state it in one of these sentences.",

  "specificite_chinoise": "1 to 2 sentences in English, POSITIVE facts only, on what ties this project to the Chinese ecosystem: who the vendor is and what it makes (from ORG FACTS), which Chinese chips/boards/standards/clouds the code targets (from the README). FORBIDDEN: negative statements and checklists ('no particular Chinese specificity', 'no integration with WeChat/Alipay', 'no ties to HiSilicon/Rockchip'), filler about 'enabling Chinese developers', and the words 'Hosted on'. If all you know is the vendor, describe the vendor in one sentence and stop.",

  "type": "Choose EXACTLY one value among: RTOS, Framework, Library, Driver, Board Support Package, Documentation, Tool, Application. Definitions: RTOS=real-time kernel; Framework=SDK or reusable infrastructure (vendor SDKs go here); Library=API to call; Driver=low-level hardware interface; Board Support Package=port of an OS/SDK to one specific board or SoC; Documentation=docs/book/tutorials without own code; Tool=CLI/desktop utility, compiler, toolchain; Application=final app or demo.",

  "equivalent_occidental": "The closest NON-CHINESE counterparts an engineer in Europe or the US would already know: 1 to 3 real projects or products of the SAME KIND (a runtime for a runtime, an SDK for an SDK, a robot SDK for a robot SDK), comma-separated, each with its owner in parentheses, e.g. 'Zephyr (Linux Foundation), FreeRTOS (Amazon)'. STRICT: never name a Chinese or Taiwanese company or product here (no Espressif/ESP-IDF, Rockchip, Allwinner, Unitree, MediaTek, etc.), never name the project's own vendor, never name the upstream project this repository forks, ports or builds on, never repeat the same product twice, never invent a product, paper or author name. Prefer 'None — …' to a weak analogy: a quadruped SDK is not the equivalent of a motor driver, a 3D-printed biped or a robot arm. For a vendor SDK tied to one chip family, name the equivalent SDK of a Western chip vendor (e.g. 'nRF Connect SDK (Nordic Semiconductor)', 'STM32Cube (STMicroelectronics)', 'Pico SDK (Raspberry Pi)'). If nothing comparable exists, write exactly: 'None — ' followed by the reason in a few words."
}}

Reply ONLY with the JSON. No markdown code block, no surrounding text."""
        system_prompt = SYSTEM_PROMPT_EN
    else:
        domaine_context = ""
        if score_info:
            dom = score_info.get("domaine_principal") or "(non déterminé)"
            score = score_info.get("score_total", 0)
            domaine_context = (
                f"DOMAINE PRÉ-CALCULÉ (par cosine similarity contre les définitions Minerva) : "
                f"{dom} — score {score}/100. Tiens-en compte pour aligner le ton et le choix "
                f"du `type`. Ne réécris pas ce label dans ta sortie : il est rempli localement.\n\n"
            )

        prompt = f"""{domaine_context}Repository : {repo_name}
Langage principal : {language or "(non détecté)"}

DESCRIPTION (champ Gitee, max 500 chars) :
{description[:500] if description else "(aucune description Gitee)"}

EXTRAIT README (nettoyé : badges, texte type de licence, TOC et longs blocs de code supprimés ; peut être tronqué) :
{cleaned_readme if cleaned_readme else "(aucun README accessible)"}

STRUCTURE DIR (extraite du README) :
{dir_info if dir_info else "(aucune section structure détectée)"}

CHIPSETS DÉTECTÉS (Hi*, RK*, STM32*, ESP32*, GD32*, MM32*, Air*) :
{hw_info if hw_info else "(aucun chipset cité)"}

CONTEXTE ORG :
{org_context if org_context else "(non documenté côté Minerva)"}

---

Génère un JSON avec EXACTEMENT ces 5 clés (pas d'autres) :

{{
  "probleme_resolu": "1 à 2 phrases techniques en français : QUEL problème spécifique ce projet résout. Pas 'fournir une solution' — sois concret. Bon exemple : 'Remplacer la pile Bluetooth propriétaire de Nordic par une implémentation open source compatible nRF52'. Mauvais exemple : 'Fournir un framework BLE moderne'.",

  "comment_ca_marche": "3 à 4 phrases en français sur l'architecture concrète : composants principaux, langage(s), dépendances notables, cibles matérielles supportées si pertinent. Cite des noms (libraries, modules, formats, protocoles) plutôt que des concepts génériques.",

  "specificite_chinoise": "1 à 2 phrases sur ce qui relie ce projet à l'écosystème chinois : organisation parente avec son rôle réel dans l'industrie chinoise, chipset vendor associé (HiSilicon, Rockchip, Allwinner, Espressif, Kendryte…), conformité à un standard chinois, intégration WeChat/Alipay/Baidu Cloud, etc. Si aucun lien spécifique au-delà de l'auteur chinois, écris littéralement : 'Hébergé sur Gitee par {owner} ; pas de spécificité chinoise particulière au-delà de l'auteur.'",

  "type": "Choisir EXACTEMENT une valeur parmi : RTOS, Framework, Library, Driver, Board Support Package, Documentation, Tool, Application. Définitions : RTOS=noyau temps réel ; Framework=infrastructure réutilisable avec inversion de contrôle ; Library=API à appeler ; Driver=interface matérielle bas niveau ; Board Support Package=portage d'un OS sur une carte précise ; Documentation=docs/livre/tutoriels sans code propre ; Tool=utilitaire CLI/desktop ; Application=app finale.",

  "equivalent_occidental": "1 à 3 projets occidentaux comparables séparés par des virgules, avec contexte minimal si non évident. Bon exemple : 'Zephyr (Linux Foundation), FreeRTOS (Amazon)'. Si aucun équivalent direct, écris : 'Aucun équivalent direct connu — combinaison spécifique de [élément distinctif vérifiable]'."
}}

Réponds UNIQUEMENT avec le JSON. Pas de bloc de code markdown, pas de texte autour."""
        system_prompt = SYSTEM_PROMPT

    try:
        client = Anthropic(api_key=api_key, max_retries=CLAUDE_MAX_RETRIES)
        response = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=CLAUDE_MAX_TOKENS,
            system=system_prompt,
            messages=[{"role": "user", "content": prompt}],
        )

        text = _response_text(response)
        if "```json" in text:
            text = text.split("```json", 1)[1].split("```", 1)[0]
        elif "```" in text:
            text = text.split("```", 1)[1].split("```", 1)[0]
        text = text.strip()

        result = json.loads(text)

        # Validation of the type against the whitelist
        type_value = (result.get("type") or "").strip()
        if type_value not in ALLOWED_TYPES:
            log.warning(f"Type LLM hors liste blanche pour {repo_name} : {type_value!r} → fallback")
            type_value = fallback["type"]

        _llm_count("ok")
        out = {
            "probleme_resolu": result.get("probleme_resolu") or fallback["probleme_resolu"],
            "comment_ca_marche": result.get("comment_ca_marche") or fallback["comment_ca_marche"],
            "specificite_chinoise": result.get("specificite_chinoise") or fallback["specificite_chinoise"],
            "type": type_value,
            "equivalent_occidental": result.get("equivalent_occidental") or fallback["equivalent_occidental"],
        }
        substance = str(result.get("substance") or "").strip().lower()
        if substance in ("ok", "insufficient"):
            out["substance"] = substance
        domaine = str(result.get("domaine") or "").strip()
        if domaine in ALLOWED_DOMAINS_EN:
            out["domaine"] = domaine
        return out
    except json.JSONDecodeError as exc:
        log.warning(f"Claude API a renvoyé un JSON invalide pour {repo_name} : {exc}")
        _llm_count("failed")
        return fallback
    except Exception as exc:
        log.warning(f"Échec Claude API pour {repo_name} : {exc}")
        _llm_count("failed")
        return fallback


def generate_fiche(repo: dict, readme: str | None, score_info: dict,
                   lang: str = DEFAULT_LANG) -> str | None:
    """Generates the complete markdown of a technical fiche (Minerva format), localized.

    Analytical fields (Problem, How, Specificity, Type, Equivalent) → Claude API
    (in the `lang` language). Deterministic fields (Maturity, Language, Score,
    Domain, source) → computed locally and localized.

    Args:
        lang: "en" (default) or "fr". Determines the LLM output language, the
            field labels, and the colon typography (EN: `Type:`,
            FR: `Type :`).

    Returns:
        str of the markdown if the fiche is valid, None if the LLM signals empty content
        (cf. _looks_like_empty_fiche). The caller (pipeline) must treat None as
        "do not publish this repo, mark skipped in state.json".
    """
    lang = _norm_lang(lang)
    full_name = repo.get("full_name") or "(unknown)"
    description = repo.get("description") or ""

    dir_structure = _parse_directory_structure(readme) if readme else {}
    hardware = _extract_hardware(readme) if readme else []

    llm = _call_claude_for_fiche(
        description=description,
        readme=readme,
        repo_name=full_name,
        language=_classify_fiche_language(description, readme, lang="en"),
        dir_structure=dir_structure,
        hardware=hardware,
        score_info=score_info,
        lang=lang,
    )

    if _looks_like_empty_fiche(llm):
        log.info(f"Fiche écartée (signal vide post-LLM) : {full_name}")
        return None

    return _compose_fiche(repo, readme, score_info, llm, lang)


def _compose_fiche(repo: dict, readme: str | None, score_info: dict,
                   llm: dict, lang: str) -> str:
    """Assembles the fiche markdown from an LLM prose dict — deterministic, no I/O.

    All localized parts (field labels, colon typography, domain display, maturity,
    repo-language label) are computed here from `lang`, so the same LLM result can
    be composed in any supported language.
    """
    lang = _norm_lang(lang)
    labels = FIELD_LABELS[lang]
    # Colon typography: non-breaking-space-like space before ':' in FR.
    sep = " :" if lang == "fr" else ":"

    def _field(key: str, value: str) -> str:
        return f"**{labels[key]}{sep}** {value}"

    full_name = repo.get("full_name") or "(unknown)"
    description = repo.get("description") or ""
    fiche_lang = _classify_fiche_language(description, readme, lang=lang)

    scores = score_info.get("scores_par_domaine") or {}
    if scores and max(scores.values(), default=0) > 0:
        top = max(scores.values())
        domaine_display = " / ".join(d for d, s in scores.items() if s == top)
    else:
        domaine_display = score_info.get("domaine_principal", "")
    if llm.get("domaine") in ALLOWED_DOMAINS_EN:
        domaine_display = _DOMAIN_EN_TO_INTERNAL[llm["domaine"]]
    domaine_display = _translate_domain(domaine_display, lang)

    maturite = infer_maturity(repo, lang=lang)
    score_total = score_info.get("score_total", 0)

    # Source-aware line: Gitee by default, GitHub for the connector's repos.
    if repo.get("_minerva_source") == "github":
        source_line = f"**GitHub{sep}** https://github.com/{full_name}"
    else:
        source_line = f"**Gitee{sep}** https://gitee.com/{full_name}"

    probleme = _clean_text(llm["probleme_resolu"])
    comment = _clean_text(llm["comment_ca_marche"])
    specificite = _clean_text(llm["specificite_chinoise"])
    equivalent = _clean_text(llm["equivalent_occidental"])
    type_ = llm["type"]

    lines = [
        "---",
        f"## {full_name}",
        _field("type", type_),
        _field("domain", domaine_display),
        _field("score", f"{score_total}/100"),
        _field("problem", probleme),
        _field("how", comment),
        _field("specificity", specificite),
        _field("equivalent", equivalent),
        _field("maturity", maturite),
        _field("language", fiche_lang),
        source_line,
        "---",
    ]
    return "\n".join(lines) + "\n"


def generate_fiche_pair(repo: dict, readme: str | None,
                        score_info: dict) -> tuple[str | None, str | None]:
    """Generates the EN + FR fiche pair from a SINGLE source of facts.

    Strategy (native bilingual, no drift):
      1. One LLM generation in English (default language) → the facts.
      2. One prose translation EN→FR (translate_fiche_prose, temperature 0) —
         same facts, French wording.
      3. Both markdowns composed deterministically via _compose_fiche.

    Cost: 1 generation + 1 translation (~2 small Haiku calls per repo).
    Type is a controlled vocabulary (RTOS, Framework…) shared by both languages.

    Returns:
        (fiche_en, fiche_fr). (None, None) if the LLM signals empty content —
        the caller must treat it as "skipped", like generate_fiche.
        If the translation fails, fiche_fr falls back to the English prose with
        French labels (logged) rather than failing the repo.
    """
    full_name = repo.get("full_name") or "(unknown)"
    description = repo.get("description") or ""

    dir_structure = _parse_directory_structure(readme) if readme else {}
    hardware = _extract_hardware(readme) if readme else []

    source = "github" if repo.get("_minerva_source") == "github" else "gitee"
    call_kwargs = dict(
        description=description,
        readme=readme,
        repo_name=full_name,
        language=_classify_fiche_language(description, readme, lang="en"),
        dir_structure=dir_structure,
        hardware=hardware,
        score_info=score_info,
        lang="en",
    )
    if source == "github":
        call_kwargs["source"] = source
    llm_en = _call_claude_for_fiche(**call_kwargs)

    # "Western equivalent" must not name a Chinese vendor (14 fiches did before
    # this check). One corrective retry, then an honest "None".
    # Same for a headquarters city that is in neither the curated facts nor the
    # README (the model placed Sophgo in Shanghai and Canaan in Beijing).
    def _prose(d: dict) -> str:
        return " ".join(str(d.get(k, "")) for k in
                        ("probleme_resolu", "comment_ca_marche", "specificite_chinoise"))

    facts = get_org_facts(full_name) or ""
    hits = chinese_vendor_hits(llm_en.get("equivalent_occidental", ""))
    cities = unsupported_cities(_prose(llm_en), facts, VENDOR_GLOSSARY, readme or "", description)
    if (hits or cities) and llm_en.get("equivalent_occidental") != "Not identified":
        notes = []
        if hits:
            notes.append(
                f"your previous answer put \"{llm_en['equivalent_occidental']}\" in equivalent_occidental. "
                f"That names Chinese/Taiwanese vendors or products ({', '.join(hits)}), which is forbidden. "
                "Give non-Chinese counterparts of the same kind, or 'None — <reason>'.")
        if cities:
            notes.append(
                f"your previous answer stated a location ({', '.join(cities)}) that is neither in ORG FACTS "
                "nor in the README. Remove every location you cannot find there.")
        log.info(f"Fiche à corriger pour {full_name} (équivalent: {', '.join(hits) or '-'} ; "
                 f"villes: {', '.join(cities) or '-'}) — nouvel essai")
        retry = _call_claude_for_fiche(
            **call_kwargs,
            retry_note="\nCORRECTION REQUIRED: " + " ALSO: ".join(notes) + "\n",
        )
        if retry.get("equivalent_occidental") != "Not identified":
            llm_en = retry
        if chinese_vendor_hits(llm_en.get("equivalent_occidental", "")):
            llm_en["equivalent_occidental"] = "None — no non-Chinese counterpart identified"
        for city in unsupported_cities(_prose(llm_en), facts, VENDOR_GLOSSARY, readme or "", description):
            for key in ("probleme_resolu", "comment_ca_marche", "specificite_chinoise"):
                val = str(llm_en.get(key, ""))
                val = re.sub(rf",?\s*(?:an?\s+)?{city}-based", "", val)
                val = re.sub(rf"\s*\(([^()]*?),\s*{city}\)", r" (\1)", val)
                val = re.sub(rf",\s*{city}(?=[,.;)])", "", val)
                llm_en[key] = val

    llm_en["equivalent_occidental"] = normalize_equivalents(
        llm_en.get("equivalent_occidental", ""),
        # README included: a project named there is what this repo builds on
        # or ports (legged_gym for unitree_rl_gym, Crazyflie for esp-drone).
        upstream_hints=f"{full_name.split('/', 1)[-1]} {description} {readme or ''}",
    )
    curated_equivalent = get_repo_notes(full_name).get("equivalent")
    if curated_equivalent:
        llm_en["equivalent_occidental"] = curated_equivalent

    if llm_en.get("substance") == "insufficient":
        log.info(f"Fiche écartée (substance insuffisante selon le LLM) : {full_name}")
        return None, None

    if _looks_like_empty_fiche(llm_en):
        log.info(f"Fiche écartée (signal vide post-LLM) : {full_name}")
        return None, None

    fiche_en = _compose_fiche(repo, readme, score_info, llm_en, "en")

    # FR prose = faithful translation of the same facts (falls back to EN prose
    # on failure inside translate_fiche_prose — never fails the repo).
    prose_fr = translate_fiche_prose(llm_en, target_lang="fr")
    llm_fr = dict(llm_en)
    llm_fr.update(prose_fr)
    fiche_fr = _compose_fiche(repo, readme, score_info, llm_fr, "fr")

    return fiche_en, fiche_fr


_TRANSLATE_SYSTEM = {
    "en": "You are a technical translator. Translate the given French text into precise, "
          "natural technical English. Preserve all proper nouns, product names, component "
          "names, acronyms, numbers and code identifiers exactly. Do not add or remove "
          "information. Output valid JSON only.",
    "fr": "Tu es un traducteur technique. Traduis le texte anglais fourni en français "
          "technique précis et naturel. Préserve exactement les noms propres, noms de "
          "produits, composants, acronymes, nombres et identifiants de code. N'ajoute ni "
          "ne retire aucune information. Réponds en JSON valide uniquement.",
}


def translate_fiche_prose(prose: dict, target_lang: str = DEFAULT_LANG) -> dict:
    """Translates the 4 prose fields of a fiche (probleme/comment/specificite/equivalent).

    Used to produce the bilingual pair (a fiche generated in one language,
    faithfully translated to the other) without re-fetch or re-analysis. The facts are
    thus identical between EN and FR.

    Args:
        prose: dict with the keys probleme_resolu, comment_ca_marche,
            specificite_chinoise, equivalent_occidental.
        target_lang: "en" (default) or "fr" — TARGET language of the translation.

    Returns:
        dict with the same keys, translated. On API/JSON failure → returns `prose`
        unchanged (fail-safe: better the source language than an empty fiche).
    """
    _ensure_dotenv_loaded()
    target_lang = _norm_lang(target_lang)
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    keys = ("probleme_resolu", "comment_ca_marche", "specificite_chinoise",
            "equivalent_occidental")
    if not api_key:
        log.warning("ANTHROPIC_API_KEY absent — traduction ignorée (prose inchangée)")
        return dict(prose)

    payload = {k: prose.get(k, "") for k in keys}
    prompt = (
        f"Translate the values of this JSON into {'English' if target_lang == 'en' else 'French'}. "
        f"Return a JSON object with the SAME keys and translated values, nothing else:\n\n"
        f"{json.dumps(payload, ensure_ascii=False)}"
    )
    try:
        client = Anthropic(api_key=api_key, max_retries=CLAUDE_MAX_RETRIES)
        response = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=CLAUDE_MAX_TOKENS,
            system=_TRANSLATE_SYSTEM[target_lang],
            messages=[{"role": "user", "content": prompt}],
        )
        text = _response_text(response)
        if "```json" in text:
            text = text.split("```json", 1)[1].split("```", 1)[0]
        elif "```" in text:
            text = text.split("```", 1)[1].split("```", 1)[0]
        result = json.loads(text.strip())
        return {k: (result.get(k) or prose.get(k, "")) for k in keys}
    except Exception as exc:
        log.warning(f"Échec traduction prose ({exc}) — prose inchangée")
        return dict(prose)


def save_fiche(fiche: str, repo_full_name: str, output_dir: str = "output/fiches") -> str:
    """Writes the fiche to {output_dir}/{slug}_fiche.md and returns the path."""
    slug = re.sub(r"[^A-Za-z0-9_\-]", "_", repo_full_name.replace("/", "_"))
    out_path = Path(output_dir) / f"{slug}_fiche.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(fiche, encoding="utf-8")
    return str(out_path)
