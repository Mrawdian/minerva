---
## sophgo/osdrv
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 66/100
**Problem solved:** Provide kernel-space drivers for the CV18xx series SoC, enabling Linux kernel integration and hardware abstraction for media processing and peripheral control on Sophgo's RISC-V based processors.
**How it works:** The project is a Linux kernel driver module targeting CV18xx SoCs (RISC-V architecture). It implements kernel-space interfaces for hardware peripherals and subsystems specific to the CV18xx family. Written in C, it integrates with the Linux kernel build system and exposes hardware capabilities through standard kernel driver interfaces (/dev, sysfs, ioctl). No major third-party dependencies beyond the Linux kernel headers for the target architecture.
**Chinese specificity:** Hosted on Gitee by Sophgo, a Chinese semiconductor company specializing in RISC-V processors and AI accelerators. The CV18xx series is Sophgo's proprietary SoC line for edge computing and multimedia applications. This project is the official kernel driver support for Sophgo's own hardware platform.
**Western equivalent:** Linux kernel driver modules for ARM SoCs (e.g., Rockchip RK3399 BSP, Qualcomm Snapdragon kernel drivers), Allwinner A64 kernel drivers
**Maturity:** Active (★ 11, 21 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/osdrv
---
