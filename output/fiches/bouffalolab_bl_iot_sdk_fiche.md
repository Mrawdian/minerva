---
## bouffalolab/bl_iot_sdk
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 67/100
**Problem solved:** Provides a lightweight IoT SDK optimized for BLE and Zigbee development on Bouffalo Lab BL702/BL706/BL702L/BL704L SoCs with constrained RAM budgets, reducing the need for proprietary vendor tools and enabling open-source application development on these specific MCUs.
**How it works:** Written primarily in C, the SDK includes a BLE stack, Zigbee component (NDA-restricted), VFS middleware, device tree support, logging utilities, and example applications for BLE, BLE Mesh, and Ethernet OTA. It targets the BL702 series MCUs and provides BSP-level abstraction with hardware reference documentation, flash cache configuration, and debugging support; core dependencies are the Bouffalo Lab chipset drivers and ARM Cortex-M MCU peripherals.
**Chinese specificity:** Maintained by Bouffalo Lab (上海芯影科技), a Chinese semiconductor company specializing in low-power BLE/WiFi/Zigbee SoCs; the SDK is tightly coupled to their proprietary BL702/BL706 chipset family, which targets cost-sensitive Chinese IoT and smart home markets.
**Western equivalent:** Zephyr RTOS (Linux Foundation; broader MCU support), nRF5 SDK (Nordic; BLE-focused but closed-source), TI SimpleLink SDK (Texas Instruments; similar layered architecture)
**Maturity:** Active (★ 295, 183 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/bouffalolab/bl_iot_sdk
---
