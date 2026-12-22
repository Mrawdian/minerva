---
## EspressifSystems/esp-rainmaker
**Type:** Framework
**Domain:** IoT
**Relevance score:** 55/100
**Problem solved:** Provides remote device control and monitoring for ESP32-based products without manual cloud configuration. Abstracts device-to-cloud provisioning, claiming, and real-time command dispatch via a managed backend.
**How it works:** Agent firmware library (C, in esp-rainmaker repo) that runs on ESP32 variants and communicates with Espressif's RainMaker Cloud backend over MQTT/HTTPS for provisioning and remote control. Device firmware defines custom parameters and devices (lights, thermostats, etc.); the cloud and mobile apps (iOS/Android) dynamically render UI without server-side configuration. Depends on ESP-IDF (the ESP32 SDK) and pulls in components for MQTT, TLS, and claiming protocols as git submodules. Supports ESP32, ESP32-S2, ESP32-S3, ESP32-C2, ESP32-C3, ESP32-C6, ESP32-H2, and ESP32-C5 (preview).
**Chinese specificity:** Espressif Systems (Shanghai, fabless) designed all supported SoCs: dual-core Xtensa LX6 or LX7 (ESP32/S-series) and RISC-V single/dual-core (C/H/C5-series), all with integrated Wi-Fi 4 and Bluetooth LE except ESP32-H2 and ESP32-P4. RainMaker Cloud is Espressif's managed backend proprietary to its chip ecosystem.
**Western equivalent:** Amazon FreeRTOS, Golioth, Azure IoT Hub SDK (Microsoft)
**Maturity:** Active (★ 11 on Gitee, updated 2026-12)
**Language:** English
**Gitee:** https://gitee.com/EspressifSystems/esp-rainmaker
---
