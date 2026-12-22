---
## EspressifSystems/esp-at
**Type:** Framework
**Domain:** IoT
**Relevance score:** 73/100
**Problem solved:** Provide a standard AT command interface (Hayes protocol) over UART/SPI for Espressif Wi-Fi and Bluetooth SoCs, allowing resource-constrained host MCUs to offload wireless connectivity without running a full SDK. Enables integration of ESP32 family modules into existing embedded products via simple text commands.
**How it works:** ESP-AT is a firmware application framework built on top of ESP-IDF (for ESP32 variants) and ESP8266_RTOS_SDK. The firmware implements a Hayes-style AT command parser and protocol handler that runs on the Espressif SoC itself, exposing Wi-Fi, Bluetooth, and 802.15.4 capabilities (depending on chip) to a host processor over UART or SPI. Supported targets: ESP8266 (Xtensa L106), ESP32/ESP32-S2 (Xtensa LX6/LX7), ESP32-C2/C3/C5/C6/C61 (RISC-V). Releases v4.2.0.0, v5.0.1.0, v5.1.0.0 track SoC compatibility. Source code and build artifacts are hosted on GitHub/Gitee.
**Chinese specificity:** Espressif Systems (Shanghai, fabless) designs the ESP32 family SoCs and maintains this official firmware framework. ESP-AT specifically targets Espressif's Wi-Fi 4 (ESP32, ESP32-S2, ESP32-C2/C3) and Wi-Fi 6 (ESP32-C6) SoCs, as well as Bluetooth and 802.15.4 radio subsystems integrated into these chips.
**Western equivalent:** nRF Connect SDK with AT command extension (Nordic Semiconductor), Arduino WiFi/Bluetooth libraries for host-to-module communication over serial (Arduino Project). None — ESP-AT is a vendor-specific firmware framework; Western equivalents typically embed the full SDK on the host MCU rather than delegate via AT commands
**Maturity:** Active (★ 51 on Gitee, 4 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-at
---
