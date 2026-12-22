---
## EspressifSystems/ESP8266_RTOS_SDK
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 87/100
**Problem solved:** Provides an RTOS-based SDK and toolchain to develop firmware for the ESP8266 (single-core Xtensa L106 Wi-Fi SoC). The repository is now in maintenance mode; v3.x releases adopt esp-idf-style structure to maintain closer alignment with the ESP32 SDK family.
**How it works:** The SDK is built on FreeRTOS, lwIP, and mbedTLS; it includes Wi-Fi drivers, TCP/IP stack, and peripheral drivers for the ESP8266. Development uses the xtensa-lx106-elf GCC toolchain (v8.4.0 for SDK v3.x, v4.8.5 for older versions). The project is organized as master (integration) and release branches; v3.x targets esp-idf-style framework while earlier versions use the legacy architecture. Build system uses Make.
**Chinese specificity:** Espressif Systems (Shanghai, fabless) designed the ESP8266 chip. The SDK is the official and primary means to develop applications for this widely-deployed Chinese Wi-Fi module used in consumer IoT and industrial edge devices across Asia.
**Western equivalent:** nRF5 SDK, Pico SDK (Raspberry Pi), STM32Cube (STMicroelectronics)
**Maturity:** Active (★ 101 on Gitee, 67 forks, updated 2026-07)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/ESP8266_RTOS_SDK
---
