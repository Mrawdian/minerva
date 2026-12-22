---
## EspressifSystems/esp-drone
**Type:** Application
**Domain:** Robotics
**Relevance score:** 73/100
**Problem solved:** Provides a flight-control firmware and hardware design for miniature drones based on Espressif ESP32/ESP32-S2, with Wi-Fi teleoperation and mobile app control, derived from the open-source Crazyflie project.
**How it works:** The core flight controller is ported from Crazyflie (GPL-3.0) and runs on single-core ESP32-S2 (Xtensa LX7, Wi-Fi 4) or dual-core ESP32 (Xtensa LX6, Wi-Fi 4 + Bluetooth 4.2). Control is provided via iOS/Android apps or gamepad over Wi-Fi; optional extension boards add barometer/optical-flow sensors for height-hold and position-hold modes. Build targets ESP-IDF v5.5 and v6.1, with experimental support for ESP32-S31 and ESP32-P4 (RISC-V).
**Chinese specificity:** Espressif Systems (Shanghai) designs the ESP32/ESP32-S2 Xtensa MCUs that form the drone's core compute platform. The project bundles Espressif's open-source ESP-IDF framework as the primary development SDK.
**Western equivalent:** Crazyflie Firmware (Bitcraze), ArduCopter (ArduPilot Foundation)
**Maturity:** Active (★ 65 on Gitee, 23 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-drone
---
