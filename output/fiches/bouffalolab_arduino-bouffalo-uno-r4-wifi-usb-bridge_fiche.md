---
## bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
**Type:** Board Support Package
**Domain:** IoT
**Relevance score:** 69/100
**Problem solved:** Expose Wi-Fi, BLE, and USB debug capabilities from a Bouffalo Lab BL616CL wireless coprocessor to an Arduino UNO R4 WiFi (RA4M1 MCU) with a WiFiS3-compatible API, enabling Arduino sketches to access network and BLE services over a unified serial bridge.
**How it works:** The BL616CL (RISC-V, Wi-Fi 6 + BLE + Zigbee wireless MCU from Bouffalo Lab) runs bridge firmware that exposes Wi-Fi station/AP, TCP/UDP/TLS, BLE HCI-over-AT, DNS, DHCP, SNTP, LittleFS, and Preferences to the RA4M1 application MCU via USB serial. The RA4M1 runs user sketches that call WiFiS3 (Arduino Wi-Fi library) and ArduinoBLE; the bridge multiplexes USB traffic between host (CMSIS-DAP, serial console), RA4M1, and BL616CL. Build targets are Linux x86_64 hosts with Arduino IDE or CLI and matching versions of the arduino-bl platform, bridge application, and ArduinoBLE.
**Chinese specificity:** Bouffalo Lab (independent fabless company in Nanjing) designed the BL616CL wireless MCU used as the coprocessor; this bridge adapts it to work with Arduino's standard UNO R4 WiFi board (which pairs Renesas RA4M1 with Bouffalo's BL616CL module).
**Western equivalent:** Arduino MKR WiFi 1010 firmware bridge (Arduino), nRF5340 DK network coprocessor firmware, Pico W Wi-Fi/Bluetooth example applications
**Maturity:** Active (updated 2026-11)
**Language:** English
**GitHub:** https://github.com/bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
---
