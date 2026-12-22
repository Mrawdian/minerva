---
## rtthread/rt-thread [MODIFIÉ]
**Type:** RTOS
**Domain:** Embedded
**Relevance score:** 100/100
**Problem solved:** Provides a scalable real-time operating system for resource-constrained embedded systems (minimum 1.2 KB RAM, 3 KB Flash) through a modular kernel architecture, eliminating the need for proprietary RTOS licensing while maintaining support across ARM Cortex-M0 to Cortex-A and MIPS architectures.
**How it works:** RT-Thread consists of three layers: a preemptive multithreading kernel written in C with primitives (semaphore, mailbox, message queue, memory management, timer); a component layer providing virtual file systems, FinSH CLI, network frameworks, and device abstraction; and an optional package ecosystem (450+ packages) installable via online management tools. Supports GCC, Keil, and IAR toolchains. Demonstrated targets include STM32F103 and broader ARM/MIPS SoC families.
**Chinese specificity:** Hosted on Gitee/GitHub by rtthread; no particular Chinese specificity beyond the author. The project is community-based and hardware-agnostic, with no documented ties to HiSilicon, Rockchip, Espressif, or other Chinese chipset vendors, nor compliance with Chinese standards.
**Western equivalent:** FreeRTOS (Amazon), Zephyr (Linux Foundation), RIOT OS
**Maturity:** Stable (★ 5600, 2279 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/rtthread/rt-thread
---
