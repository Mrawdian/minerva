---
## sophgo/sophpi
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 78/100
**Problem solved:** Provide a unified BSP and SDK for the Sophgo CV18xx/SG200x vision SoC family, bundling Linux kernel, U-Boot bootloader, RT-Thread RTOS ports, sensor/panel drivers, and AI inference libraries (tdl_sdk) to accelerate development of embedded vision applications.
**How it works:** The repository integrates a Linux 5.10 kernel port, U-Boot, RT-Thread RTOS (via cvi_rtt branch), and Sophgo's TDL (inference) SDK. It supports multiple board configurations (cv180zb, cv1900b, cv1842cp, cv1811ha, cv1815j, cv1815k) with different storage backends (SPI-NOR, SPI-NAND, eMMC). Build system uses shell scripts (envsetup_soc.sh, defconfig) and includes sensor drivers (GC2053, GC2093, SC035HGS, SC231HAI, OV OS08C10, etc.), panel drivers, and USB/Wi-Fi modules (AIC8800). Primary languages are C and shell; it also references AliOS (cvi_alios) build paths.
**Chinese specificity:** Sophgo (算能科技) is a Chinese fabless chip company providing SDKs for its CV180x/CV181x/SG200x family of RISC-V-based vision SoCs (which contain T-Head C906 cores and optionally ARM Cortex-A53 cores). The repository targets embedded vision use cases common in Chinese IoT markets (smart doorbells, surveillance cameras) and integrates Chinese sensor manufacturers (CVSENS, Etron, GigaDevice for memory).
**Western equivalent:** Xilinx Vitis Embedded Platform (Xilinx), ARM Ecosystem FVP (Arm Holdings), Yocto/OpenEmbedded (Linux Foundation)
**Maturity:** Active (★ 61, 35 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/sophpi
---
