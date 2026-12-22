---
## EspressifSystems/esp-at
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 73/100
**Problem solved:** Provides a standardized AT command interface for Espressif ESP32/ESP8266/ESP32-S2 SoCs to enable wireless connectivity (Wi-Fi, Bluetooth) integration with resource-constrained host processors without requiring full TCP/IP stack implementation on the host side.
**How it works:** AT command firmware framework built on top of ESP-IDF and ESP8266-RTOS-SDK, running on the target Espressif SoC (ESP32, ESP32-C2, ESP32-C3, ESP32-C5, ESP32-C6, ESP32-C61, ESP32-S2). Implements a command-response protocol layer with built-in Wi-Fi, Bluetooth LE, and MQTT command sets. Host communicates via UART or SPI serial interface. Supports custom AT command definition. Available in pre-compiled binary releases for multiple chip variants.
**Chinese specificity:** Official Espressif Systems (Shanghai-based WiFi/Bluetooth SoC vendor) firmware framework; mirrored on Gitee CN. No integration with Alipay/WeChat/Baidu Cloud or adherence to Chinese standards beyond serving as Espressif's primary AT solution for the Chinese market.
**Western equivalent:** Nordic Semiconductor nRF5 SDK AT mode, Texas Instruments SimpleLink SDK AT command sets, Qualcomm/Snapdragon Modem AT interfaces — but ESP-AT is Espressif's proprietary offering for its own SoC lineup.
**Maturity:** Active (★ 51, 4 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-at
---
