---
## EspressifSystems/esp-iot-bridge
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 60/100
**Problem solved:** Enable Espressif SoCs (ESP32 and variants) to function as network bridges connecting multiple interface types (SPI, SDIO, USB, Wi-Fi, Ethernet, cellular) to provide transparent Internet access to hosts or other networked devices.
**How it works:** The solution implements a bridge framework written in C for ESP-IDF (Espressif IoT Development Framework), with modular components handling protocol conversion between different physical interfaces (SPI/SDIO/USB host modes, Wi-Fi SoftAP/station, Ethernet MAC, cellular modem integration). Reference examples cover router emulation, wireless NIC exposure (USB/SPI/SDIO), wired gateway, 4G hotspot, and host-MCU scenarios. Per-target sdkconfig defaults support ESP32, C2, C3, C5, C6, C61, S2, S3, S31, and P4 variants.
**Chinese specificity:** Espressif Systems (乐鑫, Shanghai-based SoC vendor) maintains this as the official reference implementation for its ESP32 ecosystem on the synchronized Gitee mirror; directly tied to Espressif's cellular modem partnerships and industrial IoT positioning in China.
**Western equivalent:** OpenWrt (generic Wi-Fi router/bridge on commodity SoCs), Android Tethering Stack (cellular bridge), but no single Western project targeting the same MCU-centric multi-interface bridge abstraction across SPI/SDIO/USB/cellular on a single firmware.
**Maturity:** Active (★ 10, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-iot-bridge
---
