---
## rtthread/rt-thread
**Type:** RTOS
**Domain:** Embedded
**Relevance score:** 100/100
**Problem solved:** Provide a scalable, open-source real-time operating system for resource-constrained MCUs (ARM Cortex-M0 with 3 KB Flash, 1.2 KB RAM) up to multi-core 64-bit ARM Cortex-A and RISC-V systems, with unified kernel design and standardized component layers (file system, networking, device framework).
**How it works:** RT-Thread is a monolithic C-language RTOS with a layered architecture: a preemptive multithreading kernel (threads, semaphores, mailboxes, message queues, timers, memory management), a component layer (FinSH CLI, virtual file system, device framework, network stack), and a package ecosystem (450+ reusable software modules). BSP and libcpu ports support ARM Cortex-M/R/A, MIPS32/64, and RISC-V cores. Builds with GCC, Keil, and IAR toolchains. The project includes both a Nano variant (3 KB Flash minimum) for microcontrollers and a full variant for resource-rich IoT devices.
**Chinese specificity:** RT-Thread (睿赛德科技, Shanghai Real-Thread) is the reference Chinese open-source RTOS (since 2006, Apache-2.0 licensed) and targets all major Chinese MCU vendors: GigaDevice GD32, WCH CH32, HPMicro RISC-V MCUs, Bouffalo Lab, Allwinner, and Loongson, alongside Western platforms (STM32, NXP). The project is maintained on GitHub; the Gitee repository is a mirror.
**Western equivalent:** FreeRTOS (Amazon), Zephyr (Linux Foundation), NuttX (Apache Software Foundation)
**Maturity:** Stable (★ 5600 on Gitee, 2278 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/rtthread/rt-thread
---
