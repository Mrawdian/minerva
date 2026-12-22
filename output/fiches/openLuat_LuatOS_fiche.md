---
## openLuat/LuatOS
**Type:** Framework
**Domain:** IoT
**Relevance score:** 72/100
**Problem solved:** Enable Lua scripting on cellular and Wi-Fi modules (Air780, Air8000 series) and select MCUs to rapidly prototype IoT firmware without C/C++ development. Abstracts hardware heterogeneity via unified Lua APIs covering 74 core libraries and 55 extension libraries.
**How it works:** LuatOS is a Lua 5.3-based runtime kernel (source in `lua/` folder) extended with 1000+ Lua APIs for networking, GPIO, UART, SPI, ADC, and cloud integration (source in `components/` and `script/`). The `luat/` folder contains the core framework; `module/` holds firmware images and demos for Hezhou Air780E (LTE Cat-M/NB-IoT), Air8000 (Wi-Fi + BLE), and Air8101 (MCU) product lines. Cross-platform CLI tool (luatos-cli) handles flashing. Supported targets span ARM (Air78x, Air81x MCUs) and potentially other architectures; exact CPU details not specified in README.
**Chinese specificity:** Hezhou (合宙通信), Shanghai-based module vendor, provides the Air780E series (LTE Cat-M/NB-IoT modems) and Air8000/Air8101 families as primary targets. The firmware and API layers are tailored to these Hezhou cellular and Wi-Fi module lineups, with legacy support for Air724UG (previous generation).
**Western equivalent:** MicroPython (open source), CircuitPython, Mongoose OS
**Maturity:** Stable (★ 1916 on Gitee, 540 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/openLuat/LuatOS
---
