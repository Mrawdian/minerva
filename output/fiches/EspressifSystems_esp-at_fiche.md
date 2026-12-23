---
## EspressifSystems/esp-at [UPDATED]
**Type:** Framework
**Domain:** IoT
**Relevance score:** 73/100
**Problem solved:** Provide a standardized AT command interface for Espressif SoCs to enable host microcontrollers with minimal resources to communicate with Wi-Fi and Bluetooth connectivity without implementing full wireless stack drivers. Reduces integration complexity for embedded systems adding wireless capability via serial or SPI.
**How it works:** ESP-AT is a firmware framework built on top of ESP-IDF (for ESP32 families) and ESP8266_RTOS_SDK (for ESP8266). It exposes AT commands over UART/SPI that a host MCU can send to control Wi-Fi, Bluetooth Classic, BLE, and 802.15.4 functions on the target Espressif SoC (Xtensa or RISC-V architecture depending on chip). The framework includes a command parser, protocol handler, and customization hooks for user-defined AT commands. Firmware images are pre-built and released for ESP8266, ESP32, ESP32-S2, ESP32-C2/C3/C5/C6/C61 and are developed in C with supporting documentation in English and Mandarin.
**Chinese specificity:** Espressif Systems (Shanghai, fabless) designs the ESP32 and ESP32-C series Wi-Fi and Bluetooth SoCs built on Xtensa and RISC-V cores; this AT framework is their official solution for integrating these chips as wireless modules into external host systems, widely used in Chinese IoT and industrial applications.
**Western equivalent:** nRF Connect SDK with AT command layer (Nordic Semiconductor), Arduino MKR WiFi AT firmware (Arduino), TI CC3135 Host Driver with AT commands
**Maturity:** Active (★ 51 on Gitee, 4 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-at
---
