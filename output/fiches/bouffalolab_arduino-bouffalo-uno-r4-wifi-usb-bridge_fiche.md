---
## bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
**Type:** Board Support Package
**Domain:** IoT
**Relevance score:** 69/100
**Problem solved:** Bridge communication between the RA4M1 application MCU on Arduino UNO R4 WiFi and a BL616CL wireless coprocessor, exposing a WiFiS3-compatible interface for Wi-Fi, BLE, and USB connectivity over a single board.
**How it works:** The bridge application runs on the BL616CL (RISC-V wireless MCU) and communicates with the RA4M1 (ARM Cortex-M4) via serial/AT commands. It exposes Wi-Fi station/AP modes (TCP, UDP, TLS, DNS, IPv6, multicast), BLE HCI transport over AT, LittleFS file storage, Preferences, SNTP time queries, DHCP, USB HID, and CMSIS-DAP debug support. The implementation is C/C++ and integrates with Arduino IDE and Arduino CLI via the arduino-bl platform package.
**Chinese specificity:** Bouffalo Lab (independent fabless in Nanjing) designs the BL616CL, a Wi-Fi 6 + BLE + Zigbee wireless MCU with RISC-V cores, which serves as the coprocessor on Arduino's UNO R4 WiFi board. The bridge firmware targets this specific Bouffalo Lab chip family.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor) for multi-core wireless bridging (Nordic Semiconductor), STM32Cube (STMicroelectronics) for ARM MCU bridging (STMicroelectronics), Arduino MKR WiFi 1010 firmware (Arduino) — though those are monolithic stacks rather than coprocessor bridges
**Maturity:** Active (updated 2026-11)
**Language:** English
**GitHub:** https://github.com/bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
---
