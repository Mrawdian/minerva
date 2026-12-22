---
## EspressifSystems/esp-adf
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 74/100
**Problem solved:** Provides a product-oriented application framework for ESP32/ESP32-S2 audio and video development, abstracting ESP-IDF low-level components (OS, drivers, network stack) into reusable services (audio playback, video playback, battery monitoring, OTA) callable via Model Context Protocol.
**How it works:** ADF v3.0 sits atop ESP-IDF v5.5.2+, restructuring the media pipeline around ESP-GMF (General Multimedia Framework) and offering standalone functional modules (playlist, board manager). Services are exposed via MCP and callable from C/C++, MicroPython, and Arduino. The architecture splits into modular product services (Wi-Fi, audio/video codecs, battery management) rather than monolithic components.
**Chinese specificity:** Espressif Systems (Shanghai) is the manufacturer of the ESP8266/ESP32 SoC family; this framework is the official high-level application layer for Espressif's own silicon, with this Gitee repository serving as a mainland Chinese mirror synchronized from GitHub.
**Western equivalent:** Zephyr RTOS with audio subsystems, FreeRTOS + TinyALSA stack, STMicroelectronics STM32 AudioWeaver integration
**Maturity:** Active (★ 75, 9 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-adf
---
