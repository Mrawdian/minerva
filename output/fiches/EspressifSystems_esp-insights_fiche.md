---
## EspressifSystems/esp-insights
**Type:** Framework
**Domain:** IoT
**Relevance score:** 78/100
**Problem solved:** Enable remote diagnostics and observability for ESP devices deployed in the field by capturing and uploading error logs, warnings, metrics, coredumps, and reset reasons to a cloud dashboard, allowing developers to identify field-specific issues that cannot be reproduced in the lab.
**How it works:** ESP Insights is a firmware agent (C/C++) integrated into ESP-IDF v5.1+ that hooks into the logging system (ESP_LOGE, ESP_LOGW macros), captures diagnostic events (via ESP_DIAG_EVENT), coredump summaries, reset reasons, and runtime metrics (heap, Wi-Fi RSSI). It transmits this telemetry via HTTPS to either the ESP Insights cloud or ESP RainMaker cloud. The agent runs on ESP32 family devices (Xtensa cores and RISC-V cores on ESP32-C/H/P series) and is configured through menuconfig.
**Chinese specificity:** ESP Insights is maintained by Espressif Systems (Shanghai), the fabless designer of the ESP32 Wi-Fi/Bluetooth SoC family. The framework is built for Espressif's ESP32 ecosystem and integrates with ESP RainMaker (Espressif's cloud IoT platform) for device telemetry aggregation.
**Western equivalent:** AWS IoT Device Defender (Amazon), Azure Insights (Microsoft), Memfault (independent), Golioth cloud SDK (independent)
**Maturity:** Active (★ 2 on Gitee, updated 2026-12)
**Language:** English
**Gitee:** https://gitee.com/EspressifSystems/esp-insights
---
