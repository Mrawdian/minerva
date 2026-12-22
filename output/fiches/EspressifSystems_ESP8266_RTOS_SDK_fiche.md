---
## EspressifSystems/ESP8266_RTOS_SDK
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 87/100
**Problem solved:** Provides an RTOS-based SDK for the ESP8266 single-core Xtensa Wi-Fi MCU, enabling firmware development with FreeRTOS scheduler, Wi-Fi stack (lwIP), and hardware drivers. The SDK is legacy; Espressif is migrating users to the unified esp-idf framework with an intermediate v3.0 release planned to adopt esp-idf architecture.
**How it works:** Written in C, built on FreeRTOS kernel and lwIP TCP/IP stack. Includes Wi-Fi 4 drivers, mbedTLS for TLS, cJSON for JSON parsing, SPIFFS for file storage, and example projects. Compilation requires the xtensa-lx106-elf GCC toolchain (v8.4.0 for v3.0+, v4.8.5 for v2.x). Targets the ESP8266 single-core Xtensa L106 processor. Repository maintains master (integration) and release branches; v3.0 planned to refactor the framework toward esp-idf conventions and update core libraries.
**Chinese specificity:** Espressif Systems (Shanghai, fabless) designed the ESP8266 and maintains this official open-source SDK. The project is specific to Espressif's low-cost ESP8266 Wi-Fi MCU family, widely used in cost-sensitive Chinese IoT and embedded-systems products.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturity:** Active (★ 101 on Gitee, 67 forks, updated 2026-07)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/ESP8266_RTOS_SDK
---
