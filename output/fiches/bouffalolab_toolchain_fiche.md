---
## bouffalolab/toolchain
**Type:** Tool
**Domain:** Embedded
**Relevance score:** 31/100
**Problem solved:** Distribute pre-built RISC-V cross-compiler toolchains (GCC 14.3, legacy XuanTie GCC, Zephyr GCC) for Bouffalo Lab MCUs and T-Head RISC-V processors across multiple host platforms (macOS ARM64, Linux ARM64/x86_64, Windows x86_64), eliminating the need for developers to build from source.
**How it works:** The repository acts as a release hub for GCC-based cross-compilation toolchains targeting RISC-V ISA. It provides pre-compiled binaries in tar.xz/7z archives for GCC 14.3 (current recommended), XuanTie GCC v2.10.2 and v2.6.1 (deprecated T-Head variants), and Zephyr GCC 1.0.0-rc1 (deprecated). The toolchain is host-agnostic, supporting macOS ARM64, Linux ARM64, Linux x86_64, and Windows x86_64. The repository contains release notes and links to binaries hosted on GitHub Releases; no source code or build scripts are included.
**Chinese specificity:** Bouffalo Lab (博流智能, Nanjing) is an independent fabless maker of RISC-V wireless MCUs (BL602/BL604, BL702–BL706, BL616/BL618, BL808). The toolchain supports compilation for Bouffalo's own RISC-V MCU line and includes a deprecated XuanTie GCC variant for T-Head (平头哥, Alibaba's chip unit) RISC-V processors.
**Western equivalent:** GCC ARM Embedded (Arm), riscv-gnu-toolchain (RISC-V International), xPack GNU RISC-V Embedded GCC (Liviu Ionescu)
**Maturity:** Active (★ 1, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/bouffalolab/toolchain
---
