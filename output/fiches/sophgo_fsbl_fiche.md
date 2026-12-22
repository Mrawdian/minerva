---
## sophgo/fsbl
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 61/100
**Problem solved:** Provide a First Stage Boot Loader (FSBL) that acts as ATF BL2 for Sophgo's CV18xx series SoCs, enabling the boot sequence before higher-level firmware stages.
**How it works:** FSBL is a minimal bootloader written in C/assembly for the CV18xx SoCs (which use T-Head C906 RISC-V cores and ARM Cortex-A53). It initializes hardware, loads and executes the next boot stage (BL3), and manages early clocking and memory setup. The repository contains the bootloader source, build scripts, and integration with Sophgo's firmware ecosystem.
**Chinese specificity:** Sophgo (算能科技), a Shanghai-based fabless chip company, designs the CV18xx / SG200x vision SoCs that this bootloader targets; these SoCs are built on T-Head C906 RISC-V architecture and are used in open-source boards such as Milk-V Duo.
**Western equivalent:** U-Boot (Denx), Das U-Boot community, Arm Trusted Firmware (Arm Holdings)
**Maturity:** Active (★ 12, 25 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/fsbl
---
