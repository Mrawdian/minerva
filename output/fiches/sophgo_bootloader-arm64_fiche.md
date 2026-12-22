---
## sophgo/bootloader-arm64
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 56/100
**Problem solved:** Provide a bootloader for Sophon AI chips (BM1684 SoC family) that initializes hardware, loads the Linux kernel, and enables the full software stack including AI inference libraries and multimedia frameworks.
**How it works:** Written in C and assembly (aarch64), built with gcc-linaro 6.3.1 cross-toolchain targeting ARM64 architecture. Integrates device-tree compilation, U-Boot tools, and kernel image loading. Build process depends on libsophon (AI runtime library), sophon-ffmpeg, sophon-opencv, and a Debian focal-based rootfs. Outputs bootable images and .deb packages for the BM1684 SoC.
**Chinese specificity:** Developed by Sophgo, a Chinese AI chip vendor specializing in edge inference processors. BM1684 is their primary datacenter and edge AI accelerator. Bootloader is essential for bringing up Sophgo's proprietary SoC ecosystem in production deployments.
**Western equivalent:** U-Boot (ARM/RISC-V bootloader), Barebox (embedded bootloader framework), Tianocore EDK2 (UEFI firmware)
**Maturity:** Active (★ 13, 26 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/bootloader-arm64
---
