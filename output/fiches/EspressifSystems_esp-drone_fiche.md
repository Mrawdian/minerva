---
## EspressifSystems/esp-drone
**Type:** Application
**Domain:** Robotics
**Relevance score:** 73/100
**Problem solved:** Provides a lightweight open-source flight-control stack for ESP32/ESP32-S2 microcontrollers to build small autonomous drones with Wi-Fi remote control, addressing the need for affordable STEAM-education drone platforms without proprietary firmware dependencies.
**How it works:** Built on ESP-IDF (v5.5 and v6.1 branches) and ported from Bitcraze's Crazyflie firmware core (GPL-3.0). Flight modes include stabilization, height-hold (requires sensor extensions), and position-hold. Control via Wi-Fi from iOS/Android apps or cfclient; supports ESP-NOW gamepad input (ESP-BOX-3). Incorporates esp32-lin DSP library for signal processing. Hardware targets: ESP32, ESP32-S2, with experimental ESP32-S31 and ESP32-P4 variants.
**Chinese specificity:** Espressif Systems (Shanghai) is the original chipset vendor for the ESP32 family; this project is an official reference implementation for educational drone use on its own SoCs. No integration with Chinese cloud services or WeChat/Alipay APIs; ties are purely organizational (Espressif fabricates these SoCs in mainland China context) and hardware-specific.
**Western equivalent:** Bitcraze Crazyflie (original firmware/hardware), ArduPilot (broader autopilot stack but not ESP-focused), PX4 (similar autopilot but more complex/aerospace-grade)
**Maturity:** Active (★ 65, 23 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-drone
---
