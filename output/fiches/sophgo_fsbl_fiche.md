---
## sophgo/fsbl
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 61/100
**Problem solved:** Provide a First Stage Boot Loader (FSBL) implementation for CV18xx series SoCs that acts as ATF BL2, enabling boot of Linux and other operating systems on these Sophgo processors without relying on proprietary bootloader binaries.
**How it works:** FSBL is a bare-metal bootloader written in C and assembly that initializes CPU, memory, and clocks, then loads and transfers control to ATF (Arm Trusted Firmware) BL2 stage. It runs on CV18xx SoCs (RISC-V or Arm-based processors from Sophgo) and bridges the gap between hardware reset and secure firmware execution. No external OS dependencies; compiled with standard toolchains (GCC for RISC-V or Arm).
**Chinese specificity:** Hosted on Gitee by Sophgo, a Chinese semiconductor company specializing in AI accelerators and SoCs. CV18xx series is Sophgo's proprietary processor line targeting edge AI and multimedia applications; this FSBL is the reference bootloader for Sophgo's ecosystem.
**Western equivalent:** U-Boot (Denx), Das U-Boot, Arm Trusted Firmware BL2 reference implementations for other ARM SoCs
**Maturity:** Active (★ 12, 25 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/fsbl
---
