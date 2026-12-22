---
## sophgo/bootloader-arm64
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 56/100
**Problem solved:** Provides bootloader and Board Support Package (BSP) code for Sophgo's Sophon AI chips (BM1684/BM1684X/BM1688 TPU SoCs and SG200x vision SoCs), enabling full-stack OS bring-up on ARM Cortex-A and T-Head RISC-V architectures.
**How it works:** Build system (Python-based toolchain download via DFSS, bash environment setup) generates a bootloader and Linux BSP targeting ARM64 (aarch64-linux-gnu). Compilation depends on GCC Linaro 6.3.1, device-tree compiler, U-Boot tools, and a focal-based Ubuntu root filesystem. The build outputs .deb packages for kernel modules, FFmpeg/OpenCV middleware libraries, and libsophon runtime; output is intended to run on BM1684-class boards.
**Chinese specificity:** Sophgo (Beijing) is a fabless chip company that designs the BM1684/BM1684X/BM1688 TPU inference SoCs and SG200x/SG2000/SG2002 vision SoCs (built on T-Head RISC-V cores and ARM Cortex-A53) targeted by this bootloader.
**Western equivalent:** Yocto Project (Linux Foundation), Buildroot (open source)
**Maturity:** Active (★ 13, 26 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/bootloader-arm64
---
