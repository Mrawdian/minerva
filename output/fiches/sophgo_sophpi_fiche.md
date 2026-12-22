---
## sophgo/sophpi
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 78/100
**Problem solved:** Provides a unified SDK and board-support-package ecosystem for Sophgo's CV180x/CV181x/SG200x vision SoCs, covering bootloader, Linux kernel, RT-Thread RTOS, AliOS, device drivers (sensors, flash, panel displays), and TDL (inference) libraries to accelerate bring-up of embedded vision and IoT devices.
**How it works:** Monolithic Git/repo-based build system (via repo manifest and shell scripts) aggregating firmware components: U-Boot bootloader, Linux 5.10 kernel, RT-Thread RTOS kernel, device drivers (image sensors: GC2093, SC035HGS, OV OS08C10; flash controllers: SPI-NOR/SPI-NAND; display panels: BT656, RGB protocols), TDL SDK for DNN inference (YOLOv8 models, hand-keypoint detection), and reference applications (IP camera, smart doorbell). Targets T-Head C906 RISC-V SoCs (CV180x/CV181x/SG200x); some boards (SG2000/SG2002) also integrate ARM Cortex-A53 cores. Primary languages: C, shell scripting.
**Chinese specificity:** Sophgo is a Beijing-headquartered fabless chip company designing the CV180x/CV181x/SG200x vision SoCs (built on T-Head RISC-V cores and used in Milk-V Duo boards). The SDK integrates RT-Thread (a Shanghai-originated RTOS) and targets sensors and peripherals common in Chinese IoT manufacturing (AIC8800 Wi-Fi chip, Etron DDR3 KGDs, flash controllers from Chinese vendors).
**Western equivalent:** Xilinx Vitis Embedded Platform, NXP i.MX SDK, Yocto Project (Linux Foundation)
**Maturity:** Active (★ 61, 35 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/sophpi
---
