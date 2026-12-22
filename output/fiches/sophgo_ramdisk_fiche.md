---
## sophgo/ramdisk
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 53/100
**Problem solved:** Provide a standard rootfs configuration and build tooling for Sophgo's CV18xx vision SoCs, enabling rapid filesystem assembly and deployment for embedded vision applications.
**How it works:** The repository contains a directory structure for building root filesystems: a 'prebuild' folder with cross-compilation headers and libraries, a 'target' folder split into platform-independent (common) and platform-dependent (overlay) configurations that merge during build, a 'tools' folder with scripts and utilities for rootfs generation, and a 'configs' folder holding file-list manifests (.txt) and device-tree image configurations (.its). Languages are primarily shell scripting and configuration files. It targets CV18xx series SoCs built on T-Head C906 RISC-V cores.
**Chinese specificity:** Sophgo (算能科技) is a Chinese fabless chip company that manufactures the CV18xx vision SoCs (featuring T-Head C906 RISC-V cores) for which this rootfs configuration is designed, particularly targeting embedded vision boards such as Milk-V Duo.
**Western equivalent:** Buildroot (Free Electrons / Buildroot community), OpenEmbedded / meta-layers (OpenEmbedded project), Yocto Project (Linux Foundation)
**Maturity:** Active (★ 1, 12 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/ramdisk
---
