---
## bouffalolab/zigpy-blz
**Type:** Library
**Domain:** IoT
**Relevance score:** 51/100
**Problem solved:** Integrate Bouffalo Lab's BLZ Zigbee radios with the zigpy Python stack to enable Zigbee device communication and Home Assistant ZHA (Zigbee Home Automation) support using BLZ hardware.
**How it works:** zigpy-blz is a Python library that wraps Bouffalo Lab Zigbee radios and exposes them to zigpy, an open-source Zigbee stack. It implements the Bouffalo Zigbee Serial Protocol (BZSP) to communicate with BLZ radio firmware on RISC-V MCUs (BL702/BL704/BL706 series). The library integrates with Home Assistant's ZHA component via a custom ZHA adapter or as a standalone pip-installable module; test coverage via pytest is included.
**Chinese specificity:** Bouffalo Lab (博流智能), a Nanjing-based independent fabless company, designs RISC-V wireless MCUs including the BL702/BL704/BL706 Zigbee + BLE chipsets that this library targets. This project enables those BLZ radios to work in home automation stacks like Home Assistant.
**Western equivalent:** bellows (zigpy project, for Silicon Labs radios), zigpy-znp (zigpy project, for Texas Instruments radios)
**Maturity:** Active (★ 8, 5 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/bouffalolab/zigpy-blz
---
