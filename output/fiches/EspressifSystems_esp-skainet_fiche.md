---
## EspressifSystems/esp-skainet
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 75/100
**Problem solved:** Enable offline wake-word detection and speech command recognition on resource-constrained ESP32/ESP32-S3 microcontrollers without cloud dependency. Provide pre-trained WakeNet and MultiNet models optimized for low memory and power consumption, with support for custom wake words and up to 200 commands.
**How it works:** ESP-Skainet is an ESP-IDF-based framework providing two main inference engines: WakeNet (wake-word detection) and MultiNet (speech command recognition without model retraining). The Audio Front-End component integrates acoustic echo cancellation (AEC), voice activity detection (VAD), blind source separation (BSS), and noise suppression (NS) using a two-microphone array. Code is C/C++ built on ESP-IDF; audio input comes from microphones, WAV/PCM files in flash, or SD card; targets ESP32 (dual-core Xtensa LX6, Bluetooth 4.2 + Wi-Fi 4) and ESP32-S3 (dual-core Xtensa LX7, Bluetooth 5 LE + Wi-Fi 4), with ESP32-S3 recommended for speech commands due to AI instruction support and high-speed octal SPI PSRAM.
**Chinese specificity:** Espressif (Shanghai, fabless) designed the ESP32 and ESP32-S3 chips used as the sole target platforms. Wake words include Chinese voice assistant names ('天猫精灵' / Tmall Genie, '小爱同学' / Xiao Ai Tong Xue) and command examples are in Simplified Chinese ('打开空调', '打开卧室灯').
**Western equivalent:** Pico Voice Leopard, Edge Impulse ML inference for microcontrollers (Edge Impulse), TensorFlow Lite for Microcontrollers (Google)
**Maturity:** Active (★ 25 on Gitee, 11 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-skainet
---
