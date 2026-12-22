---
## EspressifSystems/esp-iot-bridge
**Type:** Framework
**Domain:** IoT
**Relevance score:** 60/100
**Problem solved:** Provides a framework for ESP32 chips to function as network bridges, transparently forwarding traffic between multiple interfaces (Wi-Fi, Ethernet, USB, SPI, SDIO) to enable IoT devices to share internet connectivity with hosts or act as cellular/wireless hotspots.
**How it works:** ESP-IoT-Bridge is an ESP-IDF-based framework offering a reusable component architecture (`iot_bridge`) combined with example applications. It supports multiple dual-connectivity scenarios: a device connects via one interface (e.g. Wi-Fi or Ethernet to WAN) while hosts attach via another (USB, SPI, SDIO, or Wi-Fi SoftAP). The examples target ESP32, ESP32-C2, C3, C5, C6, C61, S2, S3, S31, and P4 (all Xtensa or RISC-V Espressif cores). It integrates optional modules such as Wi-Fi Mesh Lite and Rainmaker, and handles 4G modem bridging via cellular modules.
**Chinese specificity:** Espressif Systems (Shanghai) designs the ESP32 family of SoCs (Xtensa and RISC-V cores with Wi-Fi, Bluetooth, and 802.15.4 radios). This framework is specifically tuned for Espressif's chip portfolio, including newer devices like the ESP32-P4 (RISC-V, Ethernet-capable) and ESP32-C6 (Wi-Fi 6).
**Western equivalent:** OpenThread Border Router (Google), nRF5340 DK examples with network bridging, Zephyr samples for multi-interface connectivity (Linux Foundation)
**Maturity:** Active (★ 10 on Gitee, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-iot-bridge
---
