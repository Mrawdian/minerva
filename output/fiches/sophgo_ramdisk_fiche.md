---
## sophgo/ramdisk [UPDATED]
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 53/100
**Problem solved:** Build and configure root filesystems (ramdisk and disk images) for Sophgo CV18xx vision SoCs, organizing platform-independent and platform-dependent files and generating bootable itb (FIT) artifacts.
**How it works:** The repository provides directory structure and tooling to assemble a rootfs from a common base layer (common/) overlaid with SoC-variant configurations (overlay/). Configuration files in .txt format specify file lists for ramdisk content; .its files drive FIT image generation. Prebuild contains cross-compilation headers and libraries; tools/ holds shell scripts and binaries for image creation. Targets are CV180x and CV181x (T-Head C906 RISC-V cores), and by extension SG200x variants used in Milk-V Duo boards.
**Chinese specificity:** Sophgo (Beijing, fabless) designs the CV180x/CV181x vision SoCs at the core of this ramdisk configuration. The CV18xx family combines T-Head RISC-V CPU cores with dedicated vision processing, deployed in edge-inference platforms like Milk-V Duo.
**Western equivalent:** Buildroot (open source), Yocto Project (Linux Foundation), OpenWrt, each providing rootfs assembly frameworks for embedded Linux on various SoCs
**Maturity:** Active (★ 1, 12 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/ramdisk
---
