---
## sophgo/ramdisk
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 53/100
**Problem solved:** Generate root filesystems for SOPHGO CV18xx series SoCs by merging platform-independent and platform-specific configuration files, reducing manual effort in cross-compilation and embedded Linux image creation for this chipset family.
**How it works:** The project organizes rootfs components into a prebuild directory (headers/libraries for cross-compilation), a target directory (common platform-independent files and overlay platform-specific files that merge during build), and tools for rootfs generation. Configuration management uses two file types: .txt files listing ramdisk contents and .its files for ITB (image tree blob) generation. Build scripts process these configurations to assemble the final filesystem image.
**Chinese specificity:** SOPHGO is a Chinese semiconductor vendor specializing in edge AI processors and CV18xx is their SoC product line; this project is the official rootfs configuration and build infrastructure for SOPHGO's embedded Linux deployments on these processors.
**Western equivalent:** Buildroot (Linux Foundation), OpenEmbedded, Yocto Project — generic rootfs/BSP frameworks; to be confirmed if SOPHGO maintains vendor-specific patches or if this is unmodified upstream Linux.
**Maturity:** Active (★ 1, 12 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/ramdisk
---
