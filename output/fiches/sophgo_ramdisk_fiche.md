---
## sophgo/ramdisk
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 53/100
**Problem solved:** Build and configure root filesystems for Sophgo CV18xx vision SoCs, automating the assembly of platform-specific and platform-independent files, kernel images, and device-tree binaries into bootable ramdisk artifacts.
**How it works:** The repository provides a build framework with three main components: prebuild (cross-compilation headers and libraries for CV18xx), target (filesystem overlay system merging platform-dependent files from overlay/ into common/ base), and tools (scripts to generate ramdisk and ITB device-tree binaries). It is primarily shell/Makefile-based, designed for Sophgo's CV180x/CV181x vision SoCs built on T-Head C906 RISC-V cores. The overlay mechanism separates SoC-specific customizations from shared kernel and rootfs content.
**Chinese specificity:** Sophgo (Beijing fabless chip company) designed the CV18xx and SG200x vision SoCs that this ramdisk configuration targets; these chips power platforms like Milk-V Duo and other RISC-V-based edge-AI boards.
**Western equivalent:** Buildroot (open source), Yocto Project (Linux Foundation), OpenWRT
**Maturity:** Active (★ 1, 12 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/ramdisk
---
