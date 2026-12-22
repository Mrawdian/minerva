---
## openLuat/LuatOS
**Type:** Framework
**Domain:** IoT
**Relevance score:** 72/100
**Problem solved:** Enable Lua scripting for rapid prototyping and development on cellular IoT modules (Air780E, Air8000 series) and MCUs, reducing time-to-market for firmware via high-level scripting instead of C.
**How it works:** LuatOS wraps Lua 5.3 VM with 74 core libraries and 55 extension libraries (1000+ APIs total) targeting Hezhou's cellular modules (Air780E, Air8000, Air8101 series) and select third-party SoCs (e.g. ESP32-C3/S3). The runtime is written in C; user scripts are Lua. The repository includes components (C extensions), the Lua VM source, core framework code, module firmware images, and a PC simulator. Build system uses GitHub Actions; developers flash modules via luatos-cli and program in Lua.
**Chinese specificity:** Hezhou (合宙通信, Shanghai) manufactures the Air780E cellular module series (LTE Cat-1, 2G fallback) and Air8000/Air8101 MCU lines that form the primary targets; LuatOS is Hezhou's official scripting runtime for these products.
**Western equivalent:** MicroPython (Damien George), CircuitPython (Adafruit), Mongoose OS (Cesanta)
**Maturity:** Stable (★ 1916 on Gitee, 540 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/openLuat/LuatOS
---
