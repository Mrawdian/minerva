---
## sophgo/sophon-sail
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 60/100
**Problem solved:** Streamline deployment of deep-learning inference and vision preprocessing (decode, resize, normalize) on SOPHON TPU accelerators by providing unified C++ and Python APIs that wrap low-level libsophon, bmcv, sophon-ffmpeg, and sophon-opencv libraries with hardware-accelerated paths for each stage.
**How it works:** SAIL (SOPHON Artificial Intelligent Library) wraps four core SOPHON libraries (libsophon runtime, bmcv image processing, sophon-ffmpeg video decode, sophon-opencv image I/O) into C++ and Python interfaces; supports three deployment modes—PCIe (host x86), SOC (cross-compiled ARM SoC), and ARM_PCIe (cross-compiled ARM with BM168x card)—using CMake build system with configurable PYTHON_EXECUTABLE, LIBSOPHON_BASIC_PATH, FFMPEG_BASIC_PATH, and OPENCV_BASIC_PATH; provides Tensor memory management and optional runtime-only build (ONLY_RUNTIME=ON) that excludes multimedia modules.
**Chinese specificity:** SOPHON is SOPHGO's proprietary in-house TPU accelerator line; SOPHGO is a Beijing-based AI chip design company. The library targets SOPHGO's BM168x and BM1688 TPU products, which are part of China's accelerator ecosystem competing with NVIDIA inference cards.
**Western equivalent:** TensorRT (NVIDIA), OpenVINO (Intel), TVM (Apache)
**Maturity:** Active (★ 20, 3 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/sophon-sail
---
