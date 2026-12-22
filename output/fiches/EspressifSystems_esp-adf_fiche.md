---
## EspressifSystems/esp-adf
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 74/100
**Problem solved:** Provide a high-level application framework for audio, video, and IoT product development on ESP32 and ESP32-S2, abstracting away low-level ESP-IDF driver complexity. ADF v3.0 redesigns the architecture around modular services and a multimedia pipeline (ESP-GMF) to reduce resource consumption and improve code reuse.
**How it works:** ESP-ADF is a layered framework built on top of ESP-IDF (v5.5.2+). ADF v3.0 integrates ESP-GMF (General Multimedia Framework) as the core media pipeline, decomposing audio/video playback, battery monitoring, and OTA into standalone, MCP-callable service modules. The framework supports development in C/C++, MicroPython, and Arduino. Hardware targets are ESP32 and ESP32-S2 SoCs (Xtensa cores); the codebase is primarily C with optional Python bindings.
**Chinese specificity:** Espressif Systems (Shanghai) designed the ESP32 and ESP32-S2 SoCs; ADF is Espressif's first-party framework for these chips. The framework targets Wi-Fi 4 and Bluetooth 5 connectivity on ESP32, and ESP32-S2.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Azure RTOS (Microsoft)
**Maturity:** Active (★ 75 on Gitee, 9 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-adf
---
