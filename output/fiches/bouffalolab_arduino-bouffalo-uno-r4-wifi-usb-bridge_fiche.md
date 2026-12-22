---
## bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
**Type:** Board Support Package
**Domain:** IoT
**Relevance score:** 69/100
**Problem solved:** Enable Arduino UNO R4 WiFi (RA4M1 MCU paired with BL616CL wireless coprocessor) to communicate with the BL616CL over USB serial and expose a WiFiS3-compatible interface, while also supporting BLE via ArduinoBLE and CMSIS-DAP debugging on a single USB connection.
**How it works:** The bridge application runs on the BL616CL (Bouffalo Lab RISC-V wireless MCU with Wi-Fi 6 + BLE + Zigbee) and communicates with the RA4M1 (Renesas ARM Cortex-M4 application MCU) via serial. It multiplexes USB traffic for host serial I/O, BLE HCI transport over AT commands, vendor USB HID, and CMSIS-DAP debug protocol. The RA4M1 user sketch links against WiFiS3 and ArduinoBLE libraries, which invoke the bridge firmware to handle network operations and Bluetooth. Written in C/C++; depends on Arduino IDE/CLI, Renesas UNO R4 platform, and matching versions of the arduino-bl platform packages.
**Chinese specificity:** Bouffalo Lab (independent fabless in Nanjing) manufactures the BL616CL wireless MCU used in this bridge. The project integrates a Bouffalo RISC-V wireless SoC with an Arduino-compatible Renesas board to provide open Wi-Fi and BLE stacks for the Arduino ecosystem.
**Western equivalent:** Arduino MKR WiFi 1010 firmware bridge (Arduino), Nordic nRF5340 DK coprocessor interface (Nordic Semiconductor)
**Maturity:** Active (updated 2026-11)
**Language:** English
**GitHub:** https://github.com/bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
---
