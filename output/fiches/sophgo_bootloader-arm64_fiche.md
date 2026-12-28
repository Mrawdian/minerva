---
## sophgo/bootloader-arm64 [UPDATED]
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 56/100
**Problem solved:** Provide a bootloader and board support package (BSP) for Sophgo's BM1684/BM1684X/BM1688 AI inference SoCs to enable Linux kernel boot and system initialization on ARM Cortex-A cores.
**How it works:** The repository contains bootloader source code and build scripts targeting Sophgo's BM1684-family TPU inference SoCs (ARM Cortex-A architecture). Build system relies on a Linaro GCC 6.3.1 ARM cross-toolchain, Ubuntu focal base filesystem, and device-tree compilation tools (dtc, u-boot-tools). The build process generates kernel images, device-tree binaries, and filesystem packages (.deb format) that integrate with libsophon (the Sophgo runtime library) and middleware components (FFmpeg, OpenCV). Build is orchestrated via shell scripts with DFSS (a Tsinghua mirror tool) for toolchain and distro downloads.
**Chinese specificity:** Sophgo (算能科技), a Beijing-headquartered fabless chip company, designs the BM1684/BM1684X/BM1688 TPU inference SoCs for which this bootloader is the entry point; the build chain includes Sophgo-specific middleware packages (sophon-ffmpeg, sophon-opencv) and integrates with libsophon, Sophgo's runtime library.
**Western equivalent:** Yocto Project (Linux Foundation), custom SoC bootloaders for inference accelerators
**Maturity:** Active (★ 13, 26 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/bootloader-arm64
---
