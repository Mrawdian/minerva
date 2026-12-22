---
## bouffalolab/bouffalo_sdk [MODIFIÉ]
**Type:** Board Support Package
**Domain:** Embedded / Edge AI
**Relevance score:** 66/100
**Problem solved:** Unify firmware builds for heterogeneous Bouffalo Lab MCU families (BL602, BL702, BL616, BL618) under a single SDK, eliminating fragmentation between separate bl_mcu_sdk and bl_iot_sdk codebases and providing a consistent peripheral abstraction layer (LHAL) across chips with different core architectures and wireless capabilities.
**How it works:** The SDK consolidates CMake-based build infrastructure, GCC 14.3 toolchain, and the LHAL peripheral abstraction layer to expose GPIO, UART, SPI, I2C, DMA, ADC, USB, AES, SHA, PKA, and other hardware interfaces with uniform APIs. It bundles FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP, and WAMR as integrated middleware. Wireless stacks (Wi-Fi 4, Wi-Fi 6, BLE, Bluetooth, Zigbee, Thread, Matter) are conditionally built per chip target using Kconfig menuconfig. Flashing via Flash Cube CLI/GUI and debugging via CKLink are included.
**Chinese specificity:** Bouffalo Lab is a Chinese semiconductor vendor designing IoT and MCU chips (BL602, BL702, BL616, BL618 families); this is their official unified SDK covering their product lineup. No specific compliance with Chinese standards or integration with Chinese cloud platforms is documented.
**Western equivalent:** Zephyr (Linux Foundation), FreeRTOS ecosystem with vendor-specific HAL layers (NXP MCUXpresso, STM32CubeMX), Espressif ESP-IDF
**Maturity:** Active (★ 148, 72 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/bouffalolab/bouffalo_sdk
---
