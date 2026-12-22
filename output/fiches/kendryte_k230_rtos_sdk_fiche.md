---
## kendryte/k230_rtos_sdk
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 50/100
**Problem solved:** Provide a complete SDK for the Kendryte K230 SoC based on RT-Smart RTOS, enabling developers to build embedded applications with integrated MicroPython support for rapid prototyping without proprietary toolchain dependencies.
**How it works:** The SDK bundles RT-Smart (a real-time OS), K230 SoC drivers, build infrastructure (Docker-based or native Ubuntu 20.04/22.04), and MicroPython via the CanMV_K230 reference application. Build output is a gzipped disk image (RtSmart_*.img.gz) for flashing via dd (Linux) or proprietary Windows tools. The toolkit includes compiler toolchain, BSP components, and documentation for custom firmware compilation.
**Chinese specificity:** Developed by Kendryte (嘉楠), a Chinese AI chip vendor headquartered in Beijing. K230 is Kendryte's proprietary SoC; the project tightly couples the RTOS port and SDK specifically to this architecture, with technical support funneled through Kendryte's developer community (kendryte.com).
**Western equivalent:** Zephyr SDK (Linux Foundation), ESP-IDF (Espressif), NuttX with vendor BSP
**Maturity:** Active (★ 20, 20 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/kendryte/k230_rtos_sdk
---
