---
## bouffalolab/toolchain
**Type:** Tool
**Domain:** Embedded
**Relevance score:** 31/100
**Problem solved:** Provide precompiled GCC cross-compilation toolchains for RISC-V development targeting Bouffalo Lab wireless MCUs, T-Head (平头哥) XuanTie processors, and Zephyr RTOS, eliminating the need to build toolchains from source.
**How it works:** The repository distributes binary releases of three toolchains: GCC RISC-V 14.3.0 (current standard), deprecated XuanTie GCC v2.10.2 and v2.6.1 (targeting T-Head cores), and deprecated Zephyr GCC RISC-V. Each toolchain is packaged as a precompiled archive for macOS ARM64, Linux ARM64, Linux x86_64, and Windows x86_64. The repository itself contains only release notes and links to GitHub Releases; actual binaries are hosted separately.
**Chinese specificity:** Bouffalo Lab (博流智能), a Nanjing-based independent fabless company, designs RISC-V wireless MCUs (BL602/BL604, BL702/BL704/BL706, BL616/BL618, BL808) and publishes toolchains for their SDK and Zephyr RTOS support. The XuanTie GCC variants target T-Head (平头哥, Alibaba's chip unit) RISC-V processor extensions.
**Western equivalent:** GCC RISC-V upstream (Free Software Foundation), Zephyr SDK (Linux Foundation)
**Maturity:** Active (★ 1, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/bouffalolab/toolchain
---
