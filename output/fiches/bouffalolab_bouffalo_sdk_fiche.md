---
## bouffalolab/bouffalo_sdk [UPDATED]
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 66/100
**Problem solved:** Unify firmware development across four Bouffalo Lab RISC-V wireless MCU families (BL602, BL702, BL616, BL618) under a single SDK, build system, and hardware abstraction layer (LHAL), eliminating fragmentation between the former bl_mcu_sdk and bl_iot_sdk.
**How it works:** BouffaloSDK is a CMake-based build framework targeting Bouffalo Lab RISC-V MCUs (BL602/BL702/BL702L/BL704L/BL616/BL618). It provides a unified peripheral driver API (LHAL) covering GPIO, UART, SPI, I2C, DMA, ADC, USB, and cryptographic accelerators; includes FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP, and WAMR; supports wireless stacks for Wi-Fi 4, Wi-Fi 6, Bluetooth, BLE, Zigbee, Thread, and Matter. Build uses GCC 14.3 toolchain and Kconfig menuconfig; flashing via Flash Cube CLI/GUI and CKLink debugger.
**Chinese specificity:** Bouffalo Lab (博流智能, Nanjing) is an independent fabless company designing RISC-V wireless MCUs. The SDK targets Bouffalo's BL602 (Wi-Fi 4 + BLE), BL702/BL704/BL706 (Zigbee + BLE), and BL616/BL618 (Wi-Fi 6 + BLE + Zigbee + multi-core) families, with native support for Chinese wireless protocols (Zigbee, Thread, Matter).
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturity:** Stable (★ 520, 193 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/bouffalolab/bouffalo_sdk
---
