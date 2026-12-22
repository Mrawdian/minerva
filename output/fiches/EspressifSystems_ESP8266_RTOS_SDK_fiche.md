---
## EspressifSystems/ESP8266_RTOS_SDK
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 87/100
**Problem solved:** Provides an RTOS-based SDK for the ESP8266 Wi-Fi SoC, offering FreeRTOS kernel, lwIP network stack, and peripheral drivers as an alternative to the simpler non-RTOS ESP8266 SDK. The project is transitioning toward an esp-idf-compatible framework to unify the ESP8266 and ESP32 development experience.
**How it works:** Built on FreeRTOS and lwIP, targeting the ESP8266 (Xtensa LX106 core). Includes Wi-Fi libraries, peripheral drivers, and core system libraries; build system uses make/menuconfig. Toolchain is xtensa-lx106-elf-gcc (versions 4.8.5 for SDK <3.0, v8.4.0 for v3.0+). The SDK exists in a master branch for integration and release branches for production maintenance. v3.0 plans to adopt the esp-idf framework architecture.
**Chinese specificity:** Espressif Systems (Shanghai) designs the ESP8266 and distributes this official SDK. The repository is a mirror on Gitee of the GitHub original.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturity:** Active (★ 101 on Gitee, 67 forks, updated 2026-07)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/ESP8266_RTOS_SDK
---
