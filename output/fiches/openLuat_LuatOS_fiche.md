---
## openLuat/LuatOS [MODIFIÉ]
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 72/100
**Problem solved:** Enable rapid IoT device firmware development via Lua scripting on Hezhou's cellular modules (Air8000/Air8101/Air780E series), avoiding proprietary C-based SDKs while supporting cellular, peripherals, and sensor integration through 1000+ APIs.
**How it works:** LuatOS wraps Lua 5.3 VM (optimized by Hezhou) with 74 core libraries and 55 extension libraries written in C. Core framework (`luat/` folder) handles task scheduling, hardware abstraction, and module integration. Supported targets are Hezhou's own ARM-based SoCs: Air8000/Air8101 (SoC variants) and Air780E series (cellular modules). Build system uses GitHub Actions; flashing via luatos-cli toolchain; BSP folders per chipset contain firmware, demos, and project templates.
**Chinese specificity:** OpenLuat is Hezhou's (合宙) official open-source initiative for their cellular module ecosystem; Hezhou manufactures the Air8000, Air8101, and Air780E series widely deployed in Chinese industrial IoT and 4G/5G IoT applications. No external standards compliance mentioned; integration is vendor-locked to Hezhou's module firmware and toolchain.
**Western equivalent:** MicroPython (Damien George), Lua RTOS (Jaume Olivé), ESP-IDF with Lua bindings (Espressif)
**Maturity:** Stable (★ 1916, 540 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/openLuat/LuatOS
---
