---
## sophgo/bootloader-riscv
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 46/100
**Problem solved:** Bootstrap and initialize RISC-V based SoCs by providing bootloader firmware that handles CPU startup, memory initialization, and handoff to the main OS or application.
**How it works:** RISC-V bootloader written in a mix of assembly (for low-level initialization) and C. Likely targets SOPHGO's RISC-V based processors. Performs tasks such as privilege mode setup, trap handler configuration, memory controller initialization, and device tree loading before jumping to the kernel or OS entry point.
**Chinese specificity:** SOPHGO is a Chinese semiconductor company specializing in AI accelerators and RISC-V SoCs. This bootloader is part of their ecosystem for deploying RISC-V systems within their product line.
**Western equivalent:** OpenSBI (RISC-V Foundation), U-Boot (bootloader used across multiple architectures including RISC-V)
**Maturity:** Active (★ 26, 45 forks, updated 2026-11)
**Language:** English
**GitHub:** https://github.com/sophgo/bootloader-riscv
---
