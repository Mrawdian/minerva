---
## EspressifSystems/esp-adf [UPDATED]
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 74/100
**Problem solved:** Provide a high-level application framework for audio, video, and IoT products on ESP32/ESP32-S2 that abstracts away low-level ESP-IDF details. ADF v3.0 redesigns the architecture around a modular media pipeline (ESP-GMF) and product-oriented services (playlist, battery monitoring, OTA) with multi-language support (C/C++, MicroPython, Arduino).
**How it works:** ESP-ADF layers on top of ESP-IDF (v5.5.2+) and uses ESP-GMF as its core multimedia framework for audio/video playback pipelines. It provides modular, standalone components (e.g. playlist manager) callable via Model Context Protocol (MCP) for easy integration into products. Supported targets are Espressif's Xtensa-based ESP32 and ESP32-S2 (and by extension, other ESP32 variants). Development languages include C/C++, MicroPython, and Arduino; the framework is optimized for low memory and CPU overhead on resource-constrained MCUs.
**Chinese specificity:** Espressif Systems (Shanghai) designs the ESP32 and ESP32-S2 SoCs (Xtensa Bluetooth/Wi-Fi MCUs); ESP-ADF is Espressif's official framework for audio/video/IoT applications on these chips.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics)
**Maturity:** Active (★ 76 on Gitee, 9 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-adf
---
