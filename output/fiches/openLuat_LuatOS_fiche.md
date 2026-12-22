---
## openLuat/LuatOS
**Type:** Framework
**Domain:** IoT
**Relevance score:** 72/100
**Problem solved:** Provide a Lua-based scripting runtime for cellular/Wi-Fi modules and MCUs, allowing rapid prototyping of IoT firmware without C/C++ compilation cycles. Hezhou bundles this with its own Air78x/Air810x cellular and Wi-Fi modules.
**How it works:** LuatOS wraps Lua 5.3 (modified by Hezhou) with ~74 core libraries and ~55 extension libraries (~1000 APIs total) for device control, networking, and peripheral abstraction. The core framework (luat folder) handles task scheduling and event dispatch; components folder contains Lua bindings for Wi-Fi, LTE, GPIO, UART, SPI, I2C, and storage. Supported targets: Hezhou's Air8000/Air8101/Air780E series (cellular/Wi-Fi SoCs), plus community ports to ESP32-C3 (RISC-V) and a PC simulator. Build system uses GitHub Actions; flashing via proprietary Luatools.
**Chinese specificity:** Hezhou (Shanghai-based maker of cellular modules) develops and maintains LuatOS as the native scripting layer for its Air780E (LTE Cat.1 bis module) and Air8000/Air8101 series. The project targets Hezhou's own hardware stack, though it also supports third-party SoCs like ESP32-C3.
**Western equivalent:** MicroPython (open source), CircuitPython, Arduino (Arduino)
**Maturity:** Stable (★ 1916 on Gitee, 540 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/openLuat/LuatOS
---
