---
## bouffalolab/bouffalo_sdk [UPDATED]
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 66/100
**Problem solved:** Unify firmware development for a family of Bouffalo RISC-V wireless MCUs (BL602, BL702, BL616, BL618) under a single SDK, build system, and peripheral abstraction layer instead of maintaining separate bl_mcu_sdk and bl_iot_sdk repositories.
**How it works:** Bouffalo SDK is a unified CMake-based build system that consolidates firmware compilation for four Bouffalo chip families. It provides LHAL (a hardware abstraction layer with common GPIO, UART, SPI, I2C, DMA, ADC, USB, and cryptographic peripheral APIs), integrates FreeRTOS and lwIP, and includes radio stacks for Wi-Fi 4, Wi-Fi 6, Bluetooth, BLE, Zigbee, Thread, and Matter. The toolchain is GCC 14.3 for RISC-V targets; flashing is handled by Flash Cube and CKLink debugger support.
**Chinese specificity:** Bouffalo Lab (博流智能, Nanjing) is an independent fabless company designing RISC-V wireless MCUs; this SDK supports all Bouffalo chip series (BL602, BL702, BL616, BL618) which combine Bluetooth, Zigbee, Thread and Wi-Fi connectivity for Chinese IoT applications.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics)
**Maturity:** Stable (★ 521, 193 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/bouffalolab/bouffalo_sdk
---
