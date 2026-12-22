---
## EspressifSystems/ESP8266_RTOS_SDK
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 87/100
**Problem solved:** Provides a legacy RTOS SDK for the ESP8266 single-core Xtensa Wi-Fi microcontroller. The repository maintains the ESP8266-specific API and drivers, though Espressif plans eventual migration to the unified ESP-IDF framework after v3.0.
**How it works:** ESP8266_RTOS_SDK is the official SDK for Espressif's ESP8266 (single-core Xtensa L106, Wi-Fi 4). It includes a master branch for integration and release branches for production hotfixes. The repository bundles FreeRTOS, lwIP, mbedTLS, SPIFFS, and other third-party libraries; build requires the Xtensa LX106 GCC toolchain (v4.8.5 for SDK <3.0, v8.4.0 for v3.0+). Development uses a Makefile-based build system (make menuconfig). V3.0 will adopt esp-idf's framework structure to align with the multi-core ESP32 ecosystem.
**Chinese specificity:** Espressif Systems (Shanghai, fabless) designed the ESP8266 and maintains this open-source SDK. The ESP8266 is ubiquitous in Chinese IoT and hobbyist projects; this repository is the canonical source for firmware development on the chip.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr (Linux Foundation)
**Maturity:** Active (★ 101 on Gitee, 67 forks, updated 2026-07)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/ESP8266_RTOS_SDK
---
