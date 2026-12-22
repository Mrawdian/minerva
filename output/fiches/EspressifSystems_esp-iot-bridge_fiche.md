---
## EspressifSystems/esp-iot-bridge
**Type:** Framework
**Domain:** IoT
**Relevance score:** 60/100
**Problem solved:** Enable Espressif microcontrollers (ESP32 series) to bridge multiple network interfaces—SPI, SDIO, USB, Wi-Fi, Ethernet, and cellular—so edge devices can act as network gateways or wireless/wired network adapters for downstream hosts (PCs, MCUs, mobile devices).
**How it works:** ESP-IoT-Bridge is a component-based firmware framework running on Espressif's dual-core Xtensa LX6/LX7 or RISC-V microcontrollers (ESP32, ESP32-S2/S3, ESP32-C2/C3/C5/C6, ESP32-P4). It implements protocol translation and bridging logic in C on top of ESP-IDF (the vendor SDK); examples include Wi-Fi router mode, USB/SPI/SDIO network interface emulation, and 4G modem aggregation. The framework provides per-target sdkconfig defaults and modular examples for rapid prototyping.
**Chinese specificity:** Espressif Systems (Shanghai) designs the ESP32 family of Wi-Fi 4 and Bluetooth-enabled microcontrollers; this framework is the first-party bridge solution optimized for Espressif's Xtensa and RISC-V MCUs and their Wi-Fi/Ethernet/USB peripherals.
**Western equivalent:** Zephyr with the networking subsystem (Linux Foundation), nRF Connect SDK (Nordic Semiconductor), STM32Cube with MCU Expansion Package (STMicroelectronics)
**Maturity:** Active (★ 10 on Gitee, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-iot-bridge
---
