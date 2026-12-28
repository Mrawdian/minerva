---
## bouffalolab/bouffalo_sdk-drivers [UPDATED]
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 64/100
**Problem solved:** Provides hardware abstraction layer (HAL), RF parameter, and SoC-level drivers for Bouffalo Lab's RISC-V wireless MCU portfolio (BL602/BL604, BL702/BL704/BL706, BL616/BL618, BL808), enabling firmware development without direct register manipulation.
**How it works:** The repository contains HAL abstractions, RF calibration parameters, and SoC drivers written in C for Bouffalo's multi-core RISC-V MCUs (which use T-Head CPU cores in some variants). It serves as a low-level foundation for the broader Bouffalo SDK, handling clock management, peripheral control, and wireless subsystem configuration. The codebase is organized by chip family and does not accept pull requests (maintained by Bouffalo Lab only).
**Chinese specificity:** Bouffalo Lab (博流智能), a Nanjing-based independent fabless company, designs this SDK to target its own RISC-V wireless MCUs: BL602/BL604 (Wi-Fi + BLE), BL702/BL704/BL706 (BLE + Zigbee), BL616/BL618 (Wi-Fi 6 + BLE + Zigbee), and BL808 (multi-core).
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr Board Support Package layer (Linux Foundation)
**Maturity:** Active (★ 6, 2 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/bouffalolab/bouffalo_sdk-drivers
---
