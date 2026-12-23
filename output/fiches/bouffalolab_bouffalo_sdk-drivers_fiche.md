---
## bouffalolab/bouffalo_sdk-drivers
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 64/100
**Problem solved:** Provide hardware abstraction layer (HAL), RF parameter, and SoC-level drivers for Bouffalo Lab's RISC-V wireless MCU family (BL602/BL604, BL702/BL704/BL706, BL616/BL618, BL808), enabling firmware development without direct register access.
**How it works:** The repository contains low-level driver code (lhal), RF tuning parameter tables (rfparam), and SoC-specific drivers for Bouffalo Lab's RISC-V MCUs. It is written in C and serves as a hardware abstraction layer for the Bouffalo SDK. Supported targets include BL602/BL604 (Wi-Fi + BLE), BL702/BL704/BL706 (BLE + Zigbee), BL616/BL618 (Wi-Fi 6 + BLE + Zigbee), and BL808 (multi-core with T-Head RISC-V cores). No PR support indicates this is a read-only mirror or vendor distribution.
**Chinese specificity:** Bouffalo Lab (博流智能) is a Nanjing-based independent fabless company designing RISC-V wireless MCUs with integrated Wi-Fi, BLE, and Zigbee; this repository supplies the driver stack for their entire chip portfolio.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturity:** Active (★ 6, 2 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/bouffalolab/bouffalo_sdk-drivers
---
