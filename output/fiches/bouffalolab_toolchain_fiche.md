---
## bouffalolab/toolchain
**Type:** Tool
**Domain:** Embedded
**Relevance score:** 31/100
**Problem solved:** Provide precompiled GCC cross-compilation toolchains targeting RISC-V processors (Bouffalo Lab SoCs and T-Head XuanTie cores) across multiple host platforms (macOS ARM64, Linux ARM64/x86_64, Windows x86_64), eliminating the need for developers to build toolchains from source.
**How it works:** The repository distributes binary releases of GCC 14.3.0 for RISC-V targets, legacy XuanTie GCC (v2.10.2, v2.6.1, now deprecated), and deprecated Zephyr GCC RISC-V. The toolchain targets T-Head XuanTie RISC-V processor variants and supports Zephyr RTOS and Bouffalo Lab SDK development. Build artifacts are published as compressed archives (.tar.xz on Unix, .7z on Windows) via GitHub Releases; the repository itself contains only release notes and version tables. Supported host platforms span macOS ARM64, Linux ARM64, Linux x86_64, and Windows x86_64, with documented OS version requirements (Ubuntu 18.04+, Debian 10+, RHEL 8+, Windows 10/11).
**Chinese specificity:** Bouffalo Lab (博流智能), an independent fabless company based in Nanjing, designs RISC-V wireless MCUs (BL602/BL604, BL702/BL704/BL706, BL616/BL618, BL808) and maintains this toolchain distribution. The repository includes deprecated XuanTie GCC, which targets T-Head (平头哥, Alibaba's semiconductor unit) RISC-V cores used in some Bouffalo Lab multi-core SoCs such as the BL808.
**Western equivalent:** GCC RISC-V toolchain distribution, arm-gnu-toolchain
**Maturity:** Active (★ 1, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/bouffalolab/toolchain
---
