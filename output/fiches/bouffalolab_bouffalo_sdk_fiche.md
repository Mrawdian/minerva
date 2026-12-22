---
## bouffalolab/bouffalo_sdk
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 66/100
**Problem solved:** Unify firmware development across multiple RISC-V wireless MCU families (BL602, BL702, BL616, BL618) under a single SDK, codebase, and peripheral abstraction layer (LHAL), eliminating the need to maintain separate bl_mcu_sdk and bl_iot_sdk repositories.
**How it works:** Bouffalo SDK provides a unified CMake-based build system with Kconfig menuconfig, GCC 14.3 toolchain, and a hardware abstraction layer (LHAL) that exposes GPIO, UART, SPI, I2C, DMA, ADC, USB, AES/SHA/PKA crypto, and other peripherals with consistent APIs across all supported chips. It bundles FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP, and WAMR; wireless stacks (Wi-Fi 4/6, Bluetooth/BLE, Zigbee, Thread, Matter) are integrated per-chip. All targets are RISC-V MCUs (Bouffalo Lab's BL602, BL702, BL616, BL618 families). Flashing uses Flash Cube (GUI and CLI) and CKLink debugger support.
**Chinese specificity:** Bouffalo Lab (博流智能, Nanjing) is an independent Chinese fabless company designing RISC-V wireless MCUs; this SDK targets its complete product line (BL602/BL704/BL616/BL618 families) which offer Wi-Fi 4/6, BLE, Zigbee, and Thread for IoT applications in mainland China and globally.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr (Linux Foundation)
**Maturity:** Active (★ 148 on Gitee, 72 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/bouffalolab/bouffalo_sdk
---
