---
## rtthread/rt-thread
**Type:** RTOS
**Domain:** Embedded
**Relevance score:** 100/100
**Problem solved:** Provide a scalable, open-source RTOS for resource-constrained MCUs (3 KB Flash, 1.2 KB RAM minimum) through to multi-core 64-bit ARM and RISC-V systems, with unified kernel architecture and standardized APIs (POSIX, CMSIS) across all supported targets.
**How it works:** RT-Thread is a C-language RTOS kernel with layered architecture: kernel core (threading, scheduling, synchronization primitives, memory management, timers), libcpu/BSP (CPU-specific startup and peripheral drivers), and modular components (VFS, FinSH CLI, network frameworks, device frameworks). It supports ARM Cortex-M0/M3/M4/M7, ARM Cortex-A (multi-core 64-bit), MIPS32/64, and RISC-V targets via per-vendor BSPs. Standard version includes package manager; Nano version is minimal kernel for extreme resource constraints. Buildable with GCC, Keil, IAR.
**Chinese specificity:** RT-Thread (睿赛德科技, Shanghai Real-Thread) is a Shanghai-based open-source RTOS started in 2006. The ecosystem includes native BSPs for Chinese MCU vendors: GigaDevice GD32, WCH CH32, HPMicro RISC-V MCUs, Bouffalo Lab, Allwinner, and Loongson; Espressif ESP32 is also supported.
**Western equivalent:** Zephyr (Linux Foundation), FreeRTOS (Amazon), ThreadX
**Maturity:** Stable (★ 5600 on Gitee, 2278 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/rtthread/rt-thread
---
