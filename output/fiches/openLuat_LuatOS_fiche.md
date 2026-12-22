---
## openLuat/LuatOS
**Type:** Framework
**Domain:** IoT
**Relevance score:** 72/100
**Problem solved:** Provide a Lua scripting runtime and development framework for cellular IoT modules, allowing developers to write business logic in Lua instead of C, with prebuilt libraries for networking, sensors, and device control.
**How it works:** LuatOS is a Lua 5.3-based virtual machine (VM source in the `lua` folder) extended with 74 core libraries and 55 extension libraries (sources in `components` and `script` folders). The core framework (`luat` folder) manages hardware abstraction; modules target Hezhou's Air800x and Air810x series (cellular modules and MCUs with ARM Cortex-M or similar cores, details to be confirmed). The runtime compiles Lua scripts to bytecode and executes them on the target; a PC simulator allows development without hardware. Tools include luatos-cli for cross-platform command-line management, and firmware images are provided per module variant.
**Chinese specificity:** LuatOS is Hezhou's (合宙通信, Shanghai) runtime environment for its Air78x cellular modules and Air800x/Air810x MCU series; the framework is tightly integrated with Hezhou's module ecosystem and documentation at docs.openluat.com.
**Western equivalent:** MicroPython (open source), Espruino (Gordon Williams), Johnny-Five (Node.js Foundation)
**Maturity:** Stable (★ 1916 on Gitee, 540 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/openLuat/LuatOS
---
