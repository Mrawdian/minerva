---
## sophgo/fsbl
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 61/100
**Problem solved:** Provide a First Stage Boot Loader (FSBL) that acts as ATF BL2 for Sophgo's CV18xx series SoCs, enabling the initial firmware loading sequence on these vision processors.
**How it works:** FSBL is a bare-metal bootloader written in C/assembly that initializes hardware and loads the next stage (ATF BL2) on CV18xx SoCs. The CV180x and CV181x variants are built on T-Head C906 RISC-V cores, while the SG200x variants also include ARM Cortex-A53 cores. The project integrates with Sophgo's SoC initialization and memory management, with no external dependencies listed beyond compiler toolchains for RISC-V and ARM targets.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the CV180x/CV181x/SG200x vision SoCs that this bootloader targets. These chips are used in boards like Milk-V Duo and serve Sophgo's AI and edge vision product line.
**Western equivalent:** None — no comparable non-Chinese project identified
**Maturity:** Active (★ 12, 25 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/fsbl
---
