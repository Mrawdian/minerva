---
## EspressifSystems/esp-adf
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 74/100
**Problem solved:** Provide a high-level application framework for audio, video, and IoT products on ESP32 and ESP32-S2, abstracting away low-level ESP-IDF details with modular product-oriented services (audio/video playback, battery monitoring, OTA). ADF v3.0 completely redesigns the architecture around a General Multimedia Framework (ESP-GMF) to reduce resource consumption and enable multiplatform development (MicroPython, Arduino, C/C++).
**How it works:** ESP-ADF is built on top of ESP-IDF (v5.5.2+) and integrates the ESP-GMF (General Multimedia Framework) as its core media pipeline. It offers standalone functional components (playlist, board manager) and modular services (audio playback, video playback, Wi-Fi, battery monitoring) callable via Model Context Protocol (MCP). Development languages include C/C++, MicroPython, and Arduino. The framework targets Espressif's Xtensa-based ESP32 and ESP32-S2 (single/dual-core Xtensa LX6/LX7, Wi-Fi 4, with or without Bluetooth 4.2/5).
**Chinese specificity:** Espressif Systems (Shanghai, fabless) designs the ESP32 and ESP32-S2 SoCs that ESP-ADF targets exclusively. This is Espressif's official audio/video/IoT application framework layered on top of their proprietary ESP-IDF SDK.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr (Linux Foundation)
**Maturity:** Active (★ 75 on Gitee, 9 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-adf
---
