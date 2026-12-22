---
## EspressifSystems/esp-insights
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 78/100
**Problem solved:** Collect and transmit runtime diagnostics (error/warning logs, stack traces, metrics, coredumps) from ESP32/ESP8266 devices in the field to a cloud dashboard, enabling post-deployment debugging of environment-specific failures (Wi-Fi dropouts, crashes under particular usage patterns) without physical access.
**How it works:** Agent firmware component (C, integrated into ESP-IDF v5.1+) captures ESP_LOGE/ESP_LOGW console logs, coredump summaries, reset reasons, and custom events via ESP_DIAG_EVENT API; transmits via HTTPS (default) or configurable transport to Espressif's Insights or RainMaker cloud. Web dashboard visualizes error logs, metrics (heap, signal strength), variables, and device group analytics. Requires menuconfig activation and an auth key.
**Chinese specificity:** Maintained by Espressif Systems (乐鑫, Shanghai), the primary ESP32/ESP8266 SoC vendor; Gitee mirror synchronized with upstream GitHub. Natively targets Espressif chipsets; no Chinese-specific cloud integration beyond optional RainMaker cloud support.
**Western equivalent:** AWS IoT Device Defender (AWS), Azure IoT Device Telemetry (Microsoft), Google Cloud IoT Core Stackdriver diagnostics. No single open-source equivalent offering integrated coredump + multi-channel telemetry for microcontrollers.
**Maturity:** Active (★ 2, updated 2026-12)
**Language:** English
**Gitee:** https://gitee.com/EspressifSystems/esp-insights
---
