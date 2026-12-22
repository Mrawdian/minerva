---
## sophgo/osdrv
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 66/100
**Problem solved:** Provide kernel-space drivers for the CV18xx vision SoC series to enable integration with Linux-based systems. The drivers abstract hardware control, memory management, and peripheral access for applications targeting Sophgo's RISC-V and ARM-based vision processors.
**How it works:** This is a Linux kernel driver package for Sophgo's CV180x and CV181x (and SG200x derivative) vision SoCs. Written in C, it implements device drivers for core peripherals and subsystems, exposing hardware capabilities through kernel interfaces (/dev, sysfs, or standard Linux kernel APIs). The CV18xx parts use T-Head C906 RISC-V cores with optional ARM Cortex-A53 support; drivers handle SoC-specific initialization, clock/power management, and I/O control required for media processing and sensor integration on Milk-V Duo and similar boards.
**Chinese specificity:** Sophgo (Beijing, fabless) designed the CV180x/CV181x/SG200x family as edge vision processors built on T-Head RISC-V cores. These SoCs are used in Milk-V Duo boards and other Chinese IoT/AI edge devices; this driver repository provides the Linux kernel integration layer those platforms require.
**Western equivalent:** Linux kernel driver trees for SoC families, e.g. drivers for Raspberry Pi or similar ARM/RISC-V boards; NXP i.MX kernel drivers
**Maturity:** Active (★ 11, 21 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/osdrv
---
