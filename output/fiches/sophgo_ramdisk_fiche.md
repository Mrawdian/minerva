---
## sophgo/ramdisk
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 53/100
**Problem solved:** Provides a customizable rootfs configuration framework for CV18xx vision SoCs, enabling cross-compilation and device-specific filesystem assembly through overlay-based platform-dependent file merging.
**How it works:** The repository contains prebuild headers and libraries for cross-compilation, a target directory with common and overlay subfolders for filesystem configuration, tools (scripts and binaries) for rootfs generation, and configuration files in txt format (file lists) and ITS format (ITB image generation). It targets Sophgo's CV180x and CV181x vision SoCs built on T-Head C906 RISC-V cores, with ARM Cortex-A53 also present in some variants. No specific programming language is highlighted; configuration is text-based.
**Chinese specificity:** Sophgo (Beijing, fabless) designed the CV180x/CV181x vision SoCs that this rootfs configuration targets; these chips integrate T-Head RISC-V cores and are used in production boards such as Milk-V Duo.
**Western equivalent:** Buildroot (Linux Foundation), Yocto Project (Linux Foundation), OpenEmbedded (independent community)
**Maturity:** Active (★ 1, 12 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/ramdisk
---
