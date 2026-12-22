---
## sophgo/fsbl
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 61/100
**Problem solved:** Provide a First Stage Boot Loader (FSBL) for Sophgo's CV18xx series SoCs, acting as the ARM Trusted Firmware (ATF) BL2 stage to initialize the processor before the main operating system loads.
**How it works:** FSBL is a low-level bootloader written in C and assembly that initializes Sophgo CV18xx (CV180x/CV181x) vision SoCs. It performs early hardware setup and handoff to the next boot stage. The CV18xx series uses T-Head C906 RISC-V cores (and ARM Cortex-A53 on SG2000/SG2002 variants). The project integrates with the ATF/BL2 boot sequence, requiring familiarity with Sophgo's SoC memory maps and peripheral initialization.
**Chinese specificity:** Sophgo (Beijing-based fabless chip company) designs the CV18xx/SG200x vision SoCs that this bootloader targets. These RISC-V–based processors are used in Milk-V Duo boards and other Sophgo-based embedded vision applications in the Chinese maker ecosystem.
**Western equivalent:** ARM Trusted Firmware (Arm Holdings), U-Boot (DENX / community), Coreboot (coreboot.org community)
**Maturity:** Active (★ 12, 25 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/fsbl
---
