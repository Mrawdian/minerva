---
## EspressifSystems/esp-iot-bridge
**Type:** Framework
**Domain:** IoT
**Relevance score:** 60/100
**Problem solved:** Provides a framework for ESP32 and ESP32-C/H/P series SoCs to function as network bridges, translating between multiple interfaces (SPI, SDIO, USB, Wi-Fi, Ethernet) and enabling devices without native network connectivity to reach the Internet via the bridge's connection.
**How it works:** The solution comprises reusable IoT-Bridge components (available in the components/ directory) and application examples demonstrating common scenarios: Wi-Fi router, wireless/wired NIC emulation over USB/SPI/SDIO, 4G hotspot, and MCU host configurations. Written in C, it leverages the ESP-IDF SDK and supports multiple ESP32 variants (ESP32, C2, C3, C5, C6, C61, S2, S3, S31, P4) with per-target sdkconfig defaults. The host-MCU mode allows one ESP32 to act as an SPI/SDIO master interfacing with another ESP32 (or similar slave) providing WAN connectivity.
**Chinese specificity:** Espressif Systems (Shanghai) is the fabless designer of the ESP32 family (Xtensa and RISC-V cores); this repository provides reference implementations for ESP32 and ESP32-C/H/P series SoCs to serve as network bridges in IoT deployments.
**Western equivalent:** Raspberry Pi Pico W projects with network bridge functionality (Raspberry Pi), Arduino MKR IoT connectivity examples (Arduino), nRF5340 DK network bridge demos (Nordic Semiconductor)
**Maturity:** Active (★ 10 on Gitee, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-iot-bridge
---
