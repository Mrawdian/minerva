---
## sophgo/bootloader-arm64
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 56/100
**Problem solved:** Provides a bootloader implementation for Sophgo's Sophon AI chips (BM1684 family). Enables boot sequence initialization and kernel loading on ARM64-based inference SoCs.
**How it works:** Written in C with ARM64 architecture targeting Sophgo BM1684-class TPU SoCs. Build system uses shell scripts and makefiles, depending on gcc-linaro-6.3.1 (aarch64 cross-compiler), device-tree-compiler, and u-boot-tools. Integrates with a Linux kernel build (linux-arm64) and userspace distribution (Ubuntu focal). The build process generates bootloader binaries and packages kernel/driver/library .deb artifacts for deployment on the SoC.
**Chinese specificity:** Sophgo (算能科技) is a Chinese fabless company that manufactures the BM1684/BM1684X/BM1688 family of ARM Cortex-A-based TPU inference SoCs; this bootloader is the official boot firmware for these chips.
**Western equivalent:** U-Boot (Denx), Das U-Boot customizations for ARM SoCs (ARM/Linaro)
**Maturity:** Active (★ 13, 26 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/bootloader-arm64
---
