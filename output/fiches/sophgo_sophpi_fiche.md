---
## sophgo/sophpi
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 78/100
**Problem solved:** Provide a unified BSP (bootloader, kernel, drivers, build system) for Sophgo's CV180x/CV181x/SG200x vision SoCs across multiple storage backends (SPI-NOR, SPI-NAND, eMMC) and OS choices (Linux, RT-Thread, AliOS).
**How it works:** The SDK bundles U-Boot bootloader, Linux 5.10 kernel, RT-Thread RTOS kernel, and AliOS (Aliyun IoT OS) alongside device drivers for sensors (camera inputs: GC2093, SC035HGS, OV OS08C10, etc.), storage (flash controllers, DDR3 configuration), display panels (BT656, RGB protocols), and Wi-Fi modules (AIC8800). Build system uses shell-based configuration (defconfig, envsetup_soc.sh) and supports both glibc and musl libc. Target CPUs are RISC-V (T-Head C906 cores in CV180x/CV181x/SG200x) with optional ARM Cortex-A53 in SG2000/SG2002.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the CV180x/CV181x/SG200x SoC families. This repository is the official SDKfor these vision processors; it integrates with Alibaba's AliOS and supports Chinese sensors and components (Etron, GigaDevice NAND, XinCun SPI-NAND).
**Western equivalent:** Xilinx Vitis Embedded Platform (Xilinx/AMD), TI Processor SDK (Texas Instruments), Altera Quartus Platform (Intel Altera)
**Maturity:** Active (★ 61, 35 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/sophpi
---
