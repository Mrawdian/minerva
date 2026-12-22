---
## EspressifSystems/esp-rainmaker
**Type:** Framework
**Domain:** IoT
**Relevance score:** 55/100
**Problem solved:** Provide a firmware framework for ESP32 devices to enable remote control and monitoring via a cloud backend without requiring cloud-side configuration; the agent handles device definition, parameter management, and cloud connectivity provisioning.
**How it works:** ESP RainMaker is a firmware agent library (C language, open-source Apache-2.0) that runs on ESP32-series SoCs (Xtensa LX6/LX7 and RISC-V variants: ESP32, ESP32-S2, ESP32-S3, ESP32-C2, ESP32-C3, ESP32-C6, ESP32-H2, etc.) and integrates with ESP-IDF. The agent exposes device metadata and parameters to a cloud backend (RainMaker Cloud), handles Wi-Fi/Bluetooth provisioning via a claiming service, and allows phone apps (iOS/Android) to dynamically render remote control UI. Dependencies are pulled via recursive Git submodules; the codebase requires ESP-IDF 4.1 or later.
**Chinese specificity:** Espressif (Shanghai, fabless) designs the ESP32 family and maintains this reference implementation; the agent targets all current ESP32 variants as the primary use case.
**Western equivalent:** nRF Cloud SDK (Nordic Semiconductor), AWS IoT Embedded C SDK (Amazon), Azure IoT Embedded SDK (Microsoft)
**Maturity:** Active (★ 11 on Gitee, updated 2026-12)
**Language:** English
**Gitee:** https://gitee.com/EspressifSystems/esp-rainmaker
---
