---
## bouffalolab/zigpy-blz
**Type:** Library
**Domain:** IoT
**Relevance score:** 51/100
**Problem solved:** Integrate Bouffalo Lab Zigbee radios into zigpy, an open-source Python Zigbee stack, enabling their use in Home Assistant ZHA and other Zigbee-based home automation systems.
**How it works:** zigpy-blz is a Python adapter library that implements the Bouffalo Zigbee Serial Protocol (BZSP) to communicate with Bouffalo Lab BLZ Zigbee radios. It plugs into zigpy (the upstream Zigbee stack) as a radio driver, translating high-level Zigbee operations into serial commands sent to the radio firmware. The library supports installation via PyPI and integrates with Home Assistant's ZHA (Zigbee Home Automation) component through a custom ZHA add-on. Dependencies include zigpy and the serial communication layer.
**Chinese specificity:** Bouffalo Lab (博流智能), a Nanjing-based fabless company, designs RISC-V wireless MCUs including the BL702/BL704/BL706 series which combine BLE and Zigbee; this library enables those SoCs to function as Zigbee coordinators and routers in home automation deployments.
**Western equivalent:** which is the upstream stack itself; for Zigbee radio adapters: zigpy-xbee (Xbee, Digi), zigpy-deconz (ConBee, Phoscon), zigpy-znp (TI Z-Stack)
**Maturity:** Active (★ 8, 5 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/bouffalolab/zigpy-blz
---
