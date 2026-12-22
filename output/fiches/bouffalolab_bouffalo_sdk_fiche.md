---
## bouffalolab/bouffalo_sdk
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 66/100
**Problem solved:** Unify firmware development across four independent Bouffalo Lab RISC-V MCU families (BL602, BL702, BL616, BL618) by merging separate bl_mcu_sdk and bl_iot_sdk into a single source tree with common build system, peripheral driver API (LHAL), and wireless stacks.
**How it works:** CMake-based build system (Make or Ninja backend) with Kconfig menuconfig, GCC 14.3 toolchain targeting RISC-V MCUs. Provides Hardware Abstraction Layer (LHAL) unifying GPIO, UART, SPI, I2C, DMA, ADC, USB, AES/SHA/PKA crypto, and media (MJPEG/camera) across chip variants. Includes FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP, and WAMR (WebAssembly) as middleware; wireless stacks (Wi-Fi 4/6, BLE, Zigbee, Thread, Matter) are integrated or selectable per chip. Single toolchain supports Windows, Linux, macOS.
**Chinese specificity:** Bouffalo Lab (Nanjing, independent fabless) designs RISC-V wireless MCUs; this SDK covers BL602/BL702/BL616/BL618 families with native support for Matter, Zigbee, and Thread protocols. BL618M/BL618DG is a multi-core SoC; SDK includes T-Head RISC-V core selection via CPU_ID parameter.
**Western equivalent:** Zephyr (Linux Foundation), nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturity:** Active (★ 148 on Gitee, 72 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/bouffalolab/bouffalo_sdk
---
