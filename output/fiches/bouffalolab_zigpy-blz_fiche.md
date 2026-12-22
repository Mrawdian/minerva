---
## bouffalolab/zigpy-blz
**Type:** Library
**Domain:** IoT
**Relevance score:** 51/100
**Problem solved:** Enable Bouffalo Lab Zigbee (BLZ) radio modules to integrate with zigpy, the open-source Python Zigbee stack, allowing Home Assistant ZHA and other zigpy-compatible platforms to control Zigbee devices via BLZ hardware.
**How it works:** zigpy-blz is a Python library that acts as a radio driver adapter, translating between zigpy's generic Zigbee interface and Bouffalo Lab's proprietary Bouffalo Zigbee Serial Protocol (BZSP). It depends on the core zigpy library, communicates with BLZ radios over UART/serial, and can be installed via PyPI or directly from source. The library integrates with Home Assistant through ZHA (Zigbee Home Automation) or via the BLZ Custom ZHA Component, which bundles zigpy-blz automatically.
**Chinese specificity:** Bouffalo Lab is a Chinese semiconductor vendor specializing in wireless IoT SoCs (BL602, BL808 series). zigpy-blz is their official integration driver for the BLZ Zigbee radio line, linking Home Assistant to Bouffalo's proprietary BZSP protocol stack.
**Western equivalent:** zigpy-xbee (Digi XBee adapters), zigpy-deconz (Dresden Elektronik ConBee II), zigpy-znp (Texas Instruments Z-Stack)
**Maturity:** Active (★ 8, 5 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/bouffalolab/zigpy-blz
---
