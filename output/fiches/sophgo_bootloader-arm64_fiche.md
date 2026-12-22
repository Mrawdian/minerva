---
## sophgo/bootloader-arm64
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 56/100
**Problem solved:** Provides bootloader and Board Support Package (BSP) for Sophgo's Sophon AI chips (BM1684/BM1684X/BM1688), enabling bare-metal boot and kernel loading on ARM Cortex-A cores. Automates cross-compilation and image packaging for the SoC platform targeting Ubuntu on ARM64.
**How it works:** Written in C and shell scripts, the bootloader uses Linaro GCC 6.3.1 (aarch64-linux-gnu) cross-toolchain and U-Boot tools for ARM64 build. It orchestrates kernel and rootfs assembly via envsetup.sh scripts, integrates with Sophon middleware (FFmpeg, OpenCV) and libsophon runtime libraries distributed as .deb packages, and builds against a prebuilt Ubuntu focal rootfs. The build system copies proprietary kernel and middleware binaries into a staged filesystem image.
**Chinese specificity:** Sophgo (Beijing, fabless) designs the Sophon BM1684/BM1684X/BM1688 TPU inference SoCs with ARM Cortex-A cores; this bootloader provides first-stage and second-stage boot along with kernel/module packaging for those chips, integrating Sophgo's proprietary runtime (libsophon) and media libraries into the deployed system image.
**Western equivalent:** U-Boot SPL + mainline U-Boot (DENX / community), Yocto Project (Linux Foundation), ARM Trusted Firmware (Arm), or vendor BSPs such as Xilinx Petalinux (Xilinx/AMD)
**Maturity:** Active (★ 13, 26 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/bootloader-arm64
---
