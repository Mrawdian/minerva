---
## EspressifSystems/esp-rainmaker [MODIFIÉ]
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 55/100
**Problem solved:** Provides firmware agent and cloud connectivity infrastructure to enable remote control and monitoring of ESP32-based IoT devices without manual cloud configuration. Abstracts device definition (custom devices/parameters) and handles claiming, authentication, and bidirectional communication with Espressif's RainMaker Cloud backend.
**How it works:** Agent-based architecture written in C, built on ESP-IDF (requires v4.1+), integrating claiming service for credential provisioning and runtime device abstraction layer. Core components include parameter definition API, secure cloud communication (TLS), and dynamic UI rendering support via metadata exchange. Targets ESP32 SoC variants (ESP32, ESP32-S2, ESP32-S3, ESP32-C2, ESP32-C3, ESP32-C6, ESP32-H2, ESP32-C5); depends on ESP-IDF build system, mbedTLS, and optional Android/iOS client apps (separate repositories).
**Chinese specificity:** Espressif Systems (Shanghai, 乐鑫) manufactures the ESP32 SoC family; this project is their proprietary cloud IoT platform for ESP devices. No integration with Chinese cloud providers (Baidu, Alibaba, Tencent) or WeChat/Alipay—represents Western-oriented IoT ecosystem despite Chinese corporate origin.
**Western equivalent:** Amazon FreeRTOS (AWS IoT Core integration), Azure IoT Hub RTOS SDK, Google Cloud IoT Python libraries—but no direct 1:1 equivalent combining zero-config cloud onboarding with dynamic device metadata and official mobile apps.
**Maturity:** Active (★ 11, updated 2026-12)
**Language:** English
**Gitee:** https://gitee.com/EspressifSystems/esp-rainmaker
---
