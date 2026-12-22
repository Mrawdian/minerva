---
## EspressifSystems/esp-at
**Type:** Framework
**Domain:** IoT
**Relevance score:** 73/100
**Problem solved:** Provide a standardized AT command interface for integrating Espressif Wi-Fi and Bluetooth SoCs (ESP32, ESP32-C3, ESP32-C6, etc.) as wireless connectivity modules into host systems with minimal firmware development. Abstracts low-level radio control behind simple serial command-response protocols for UART-connected MCUs and embedded Linux devices.
**How it works:** ESP-AT is an application framework layered on top of ESP-IDF (the official Espressif SDK) that exposes Wi-Fi, Bluetooth, and TCP/IP functionality through Hayes-style AT commands. The firmware runs on the target SoC (dual-core Xtensa LX6 on ESP32, single-core RISC-V on ESP32-C3/C6, etc.) and communicates with a host MCU or embedded system via UART. It provides built-in AT command parsing, protocol handlers for common standards (HTTP, MQTT, TCP/UDP), and support for user-defined custom commands. Development targets Windows, Linux, and macOS; prebuilt binaries and source are available.
**Chinese specificity:** Espressif Systems (Shanghai, fabless) designs the target SoCs: ESP32 (dual-core Xtensa, Wi-Fi 4, Bluetooth 4.2), ESP32-S2 (single-core Xtensa, Wi-Fi 4), ESP32-C3/C6 (RISC-V, Wi-Fi 4 or Wi-Fi 6, Bluetooth 5 LE, some with 802.15.4). The framework is maintained by Espressif's official esp-at team and mirrored on Gitee as the domestic repository.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor) for nRF5x/nRF9x (Nordic Semiconductor), STM32Cube for STM32 (STMicroelectronics), TI-RTOS or SimpleLink for TI wireless MCUs
**Maturity:** Active (★ 51 on Gitee, 4 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-at
---
