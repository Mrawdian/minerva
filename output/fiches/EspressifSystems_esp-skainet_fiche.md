---
## EspressifSystems/esp-skainet
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 75/100
**Problem solved:** Provide on-device wake-word detection and speech command recognition for ESP32/ESP32-S3 without requiring cloud connectivity. Enable always-listening voice assistants with low memory footprint on Espressif's microcontrollers.
**How it works:** ESP-Skainet bundles two inference models: WakeNet (wake-word detector) and MultiNet (speech command recognizer supporting up to 200 Chinese/English commands). Both run offline via ESP-IDF on ESP32 (dual-core Xtensa LX6, 2–8 MB RAM) or ESP32-S3 (dual-core Xtensa LX7 with AI acceleration, octal SPI PSRAM). Audio input is from microphone, SD card, or flash-stored WAV/PCM. The Audio Front-End (AFE) module provides AEC, VAD, BSS, and noise suppression; the two-microphone AFE is Alexa-qualified. Models are pre-trained; no retraining required for new commands.
**Chinese specificity:** Espressif (Shanghai) designed the ESP32 and ESP32-S3 Xtensa MCUs and the esp-idf SDK. ESP-Skainet includes wake-word models for Chinese commands (Tmall Genie / 天猫精灵, Xiao Ai Tong Xue / 小爱同学) and supports Chinese speech-command vocabulary such as 'Turn on the air conditioner' (打开空调) and 'Turn on the bedroom light' (打开卧室灯).
**Western equivalent:** Alexa Voice Service Integration for AWS IoT Core (Amazon), Google Home SDK (Google)
**Maturity:** Active (★ 25 on Gitee, 11 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-skainet
---
