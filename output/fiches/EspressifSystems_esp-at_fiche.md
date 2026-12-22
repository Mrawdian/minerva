---
## EspressifSystems/esp-at
**Type:** Framework
**Domain:** IoT
**Relevance score:** 73/100
**Problem solved:** Provide a standardized AT command interface for Espressif ESP32 and ESP8266 SoCs to enable resource-constrained host platforms (microcontrollers, embedded systems) to control Wi-Fi and Bluetooth connectivity without implementing full TCP/IP stacks on the host.
**How it works:** ESP-AT is an AT command firmware framework built on ESP-IDF and ESP8266-RTOS-SDK, running on-chip on ESP32-C2, ESP32-C3, ESP32-C5, ESP32-C6, ESP32-C61, ESP32, and ESP32-S2 SoCs (Xtensa and RISC-V cores). The framework exposes a large command set over UART/SPI and handles Wi-Fi, Bluetooth, TCP/IP, DNS, TLS, and custom user-defined commands; a host MCU sends ASCII AT commands and parses text responses. Written in C, it depends on the vendor's ESP-IDF or ESP8266-RTOS-SDK, and supports Windows, Linux, and macOS build hosts.
**Chinese specificity:** Espressif Systems (Shanghai) is the fabless designer of the ESP32 and ESP8266 SoC families. This project targets Espressif's Wi-Fi and Bluetooth SoCs exclusively, which are widely deployed in Chinese IoT and smart-device markets.
**Western equivalent:** Arduino AT Command Interpreter (Arduino), Mbed OS AT-command modem driver support (Arm Mbed), u-blox AT Command Set for cellular modules (u-blox)
**Maturity:** Active (★ 51 on Gitee, 4 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-at
---
