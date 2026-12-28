---
## EspressifSystems/esp-iot-bridge [UPDATED]
**Type:** Framework
**Domain:** IoT
**Relevance score:** 60/100
**Problem solved:** Provide a reference firmware and framework for configuring ESP32 chips to bridge multiple network interfaces (SPI, SDIO, USB, Wi-Fi, Ethernet, cellular) and act as Internet gateways, wireless/wired NICs, or hotspots without building from scratch.
**How it works:** ESP-IoT-Bridge is an ESP-IDF-based framework that bundles reference examples for common gateway scenarios: Wi-Fi router mode, USB/SPI/SDIO network interface bridging, Ethernet LAN switching, and 4G cellular hotspot conversion. Code is primarily C (firmware); examples target ESP32, ESP32-S2, ESP32-S3, ESP32-C2, ESP32-C3, ESP32-C5, ESP32-C6, ESP32-S31, and ESP32-P4 (Xtensa and RISC-V cores). It leverages the lwIP TCP/IP stack and peripherals for SPI/SDIO/USB host/slave modes.
**Chinese specificity:** Espressif (Shanghai, fabless) designed the ESP32 family (Xtensa and RISC-V cores with Wi-Fi 4/6, Bluetooth LE) and publishes ESP-IDF as the reference SDK; this repository demonstrates Espressif's IoT connectivity strategy across its entire ESP product line.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturity:** Active (★ 10 on Gitee, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-iot-bridge
---
