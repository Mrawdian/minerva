---
## bouffalolab/bouffalo_sdk
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 66/100
**Problem solved:** Unify firmware development across four Bouffalo Lab RISC-V wireless MCU families (BL602, BL702, BL616, BL618) by merging separate bl_mcu_sdk and bl_iot_sdk repositories into a single source tree with consistent HAL, build system, and middleware. Eliminates the need to maintain and port code to multiple separate SDKs.
**How it works:** CMake-based build system (Make or Ninja backend) for RISC-V MCUs using GCC 14.3 toolchain. LHAL (Bouffalo Hardware Abstraction Layer) provides unified peripheral drivers (GPIO, UART, SPI, I2C, DMA, ADC, USB, AES, SHA, TRNG, PKA) across all chips. Includes FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP, WAMR (WebAssembly). Wireless stacks: Wi-Fi 4/6, BLE, Bluetooth, Zigbee, Thread, Matter. Kconfig menuconfig for feature selection. Supported targets: BL602 (Wi-Fi 4 + BLE), BL702/BL702L/BL704L (Zigbee + Thread), BL616/BL616CL (Wi-Fi 6 + BLE + Zigbee), BL618M/BL618DG (multi-core).
**Chinese specificity:** Bouffalo Lab (博流智能, Nanjing) is an independent fabless company designing RISC-V wireless MCUs for IoT and embedded applications. This SDK covers all current Bouffalo Lab chip families and is a core development asset for the Chinese IoT MCU ecosystem.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr RTOS (Linux Foundation)
**Maturity:** Active (★ 148 on Gitee, 72 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/bouffalolab/bouffalo_sdk
---
