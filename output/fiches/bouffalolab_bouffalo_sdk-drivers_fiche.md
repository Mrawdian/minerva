---
## bouffalolab/bouffalo_sdk-drivers [MODIFIÉ]
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 64/100
**Problem solved:** Provide open-source hardware abstraction layer (HAL), RF parameter management, and system-on-chip drivers for Bouffalo Lab microcontroller platforms, eliminating vendor lock-in to proprietary driver distributions.
**How it works:** The SDK contains HAL abstractions (lhal), RF parameter tables (rfparam), and SoC-specific drivers written in C. It acts as a low-level bridge between bootloaders/RTOS and Bouffalo Lab chipsets. No external dependencies are listed in the accessible metadata; integration typically occurs within embedded build systems targeting Bouffalo Lab SoCs. The project explicitly states 'no PR support', indicating it is a snapshot distribution rather than an open-contribution project.
**Chinese specificity:** Bouffalo Lab is a Shanghai-based fabless semiconductor company specializing in wireless and IoT SoCs (BL602, BL616, BL618, etc.). This project is the official driver distribution for their chip lineup, anchoring ecosystem development in China's microcontroller and IoT device sector.
**Western equivalent:** ST Microelectronics STM32Cube HAL, NXP MCUXpresso SDK, Espressif ESP-IDF device drivers
**Maturity:** Active (★ 6, 2 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/bouffalolab/bouffalo_sdk-drivers
---
