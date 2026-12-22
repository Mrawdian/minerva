---
## EspressifSystems/esp-rainmaker
**Type:** Framework
**Domain:** IoT
**Relevance score:** 55/100
**Problem solved:** Provides a firmware SDK and cloud-connected provisioning system for ESP32 devices to enable remote control and monitoring without manual cloud configuration. Abstracts device definition and parameter management so that phone apps can dynamically render UI based on firmware-declared capabilities.
**How it works:** ESP RainMaker is a firmware agent library (C language, built on ESP-IDF) that runs on ESP32-series SoCs (Xtensa cores and RISC-V cores on ESP32-C/H variants). It includes a claiming service for credential provisioning, communicates with an Espressif-hosted RainMaker Cloud backend, and works with Android/iOS companion apps. The repo uses git submodules to manage dependencies and requires ESP-IDF 4.1 or later; examples demonstrate integration patterns for device drivers and parameter definitions.
**Chinese specificity:** Espressif Systems (Shanghai) designed the ESP32 and ESP32-C6/H2/C5 families around which this framework is built; the solution targets these Espressif SoCs and routes all device-cloud connectivity through Espressif's RainMaker Cloud service.
**Western equivalent:** AWS IoT Device SDK (Amazon), Azure IoT SDK (Microsoft), Google Cloud IoT Core libraries (Google)
**Maturity:** Active (★ 11 on Gitee, updated 2026-12)
**Language:** English
**Gitee:** https://gitee.com/EspressifSystems/esp-rainmaker
---
