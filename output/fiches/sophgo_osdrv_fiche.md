---
## sophgo/osdrv [UPDATED]
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 66/100
**Problem solved:** Provide kernel-space drivers for Sophgo's CV18xx vision SoC family, enabling Linux to manage peripherals and hardware acceleration on boards like Milk-V Duo (which pair RISC-V and ARM cores).
**How it works:** Linux kernel drivers written in C targeting Sophgo's CV180x/CV181x/SG200x SoCs, which integrate T-Head C906 RISC-V cores and ARM Cortex-A53 processors. The repository supplies low-level device drivers (memory mapping, clocking, I/O subsystems) required by the Linux kernel to interact with SoC peripherals and accelerators. Builds as a kernel module or compiled into the kernel image for CV18xx-based boards.
**Chinese specificity:** Sophgo (Beijing) is a fabless chip company that designs the CV18xx/SG200x vision SoCs used in Milk-V Duo boards; these SoCs combine T-Head RISC-V cores with ARM execution contexts. This driver repository is essential infrastructure for Linux support on Sophgo's open-hardware compute modules.
**Western equivalent:** Xilinx Zynq Linux BSP, Altera SoC EDS, Raspberry Pi Linux kernel drivers (Raspberry Pi Foundation) — none are exact equivalents because CV18xx is a specific vision SoC family (Raspberry Pi), but these represent similar vendor-supplied kernel drivers for heterogeneous SoCs
**Maturity:** Active (★ 11, 21 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/sophgo/osdrv
---
