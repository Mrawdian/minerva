---
## openLuat/LuatOS [UPDATED]
**Type:** Framework
**Domain:** IoT
**Relevance score:** 72/100
**Problem solved:** Provide a Lua scripting runtime and SDK for rapid application development on cellular and Wi-Fi modules, allowing developers to write business logic in Lua instead of C/C++.
**How it works:** LuatOS is a Lua 5.3 virtual machine (embedded in the runtime) extended with 74 core libraries and 55 extension libraries totalling over 1000 APIs. The core framework (`luat` folder) manages initialization and scheduling; the `components` folder contains Lua bindings to hardware peripherals (GPIO, UART, SPI, I2C, cellular stack, Wi-Fi, etc.); `module` folder holds firmware and reference projects for Hezhou Air780E (LTE Cat.1 bis), Air8000 series (also LTE), Air8101 MCUs, and third-party targets including ESP32-C3 (RISC-V). Build system uses GitHub Actions for automation.
**Chinese specificity:** Hezhou (合宙通信), a Shanghai-based module maker, designed LuatOS as the native scripting layer for its Air780E LTE Cat.1 bis module family and Air8000/Air8101 series. The runtime is officially targetted at Hezhou's own cellular and MCU products.
**Western equivalent:** MicroPython (open source), CircuitPython, Mongoose OS
**Maturity:** Stable (★ 1922 on Gitee, 541 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/openLuat/LuatOS
---
