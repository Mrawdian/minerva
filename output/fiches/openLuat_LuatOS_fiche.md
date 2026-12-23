---
## openLuat/LuatOS [UPDATED]
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 72/100
**Problem solved:** Provide a Lua scripting runtime and development framework for cellular/Wi-Fi modules and MCUs, allowing developers to write business logic in Lua instead of C/C++ and deploy it on proprietary Hezhou Air-series modules or supported third-party platforms.
**How it works:** LuatOS is a Lua 5.3-based virtual machine (VM source in /lua, optimized by Hezhou) wrapped in a core framework (/luat) that exposes 74 core libraries, 55 extension libraries, and over 1000 APIs through Lua bindings. The runtime supports Hezhou cellular modules (Air780E LTE Cat.1 bis, Air8000/Air8101 series) and can run on ARM MCUs (via BSP in /module), a PC simulator, and third-party targets like ESP32-C3 (RISC-V). Components (/components) provide firmware, device drivers, and demo projects; a cross-platform CLI tool (luatos-cli) handles flashing and development.
**Chinese specificity:** Hezhou (合宙通信), a Shanghai-based maker of cellular and Wi-Fi modules, develops and maintains LuatOS as its primary scripting framework. The runtime is specifically optimized for Hezhou's Air780E (LTE Cat.1 bis module) and Air8000/Air8101 MCU series, with firmware and reference designs bundled in the repository.
**Western equivalent:** MicroPython (open source), CircuitPython, Espruino
**Maturity:** Stable (★ 1916 on Gitee, 540 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/openLuat/LuatOS
---
