---
## sophgo/sophpi
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 78/100
**Problem solved:** Provide an open-source SDK and BSP for the SOPHGO CV18xx/SG200x family of computer vision SoCs, enabling firmware development across multiple boot paths (SPI-NOR, SPI-NAND, eMMC) and OS choices (Linux, RT-Thread, AliOS) without reliance on proprietary toolchains.
**How it works:** Build system (Makefile-based with envsetup scripts) orchestrates compilation of bootloader (U-Boot/FSBL), Linux kernel (5.10), device drivers (sensors: GC2093, SC035HGS, OV OS08C10; display controllers: ST7789P3, GC9307; storage: SPI-NOR/NAND flash), RT-Thread RTOS kernel, and application firmware. Includes sensor drivers, ISP pipeline tuning, DDR configuration, and board-level device tree definitions for cv1800/cv1801/cv1810/cv1811/cv1812/cv1815/cv1900/cv1901/cv1842 variants. Multilingual (CN+EN) documentation and repo manifest (XML subtree) management.
**Chinese specificity:** SOPHGO is a Chinese semiconductor company designing the CV18xx vision processor family for edge AI applications; this is their official reference implementation SDK. The project demonstrates integration with Chinese ecosystem components: AliOS (Alibaba), RT-Thread (open-source RTOS popular in Chinese IoT/robotics), and Chinese sensors/peripherals (HiMax, GalaxyCore, SmartSens, Etron DDR3 KGDs).
**Western equivalent:** Raspberry Pi (broadcom-bsp), Xilinx Vivado/PetaLinux (Zynq), NXP i.MX BSP (Linux Foundation Yocto layers)
**Maturity:** Active (★ 61, 35 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/sophpi
---
