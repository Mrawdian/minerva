---
## EspressifSystems/esp-skainet
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 75/100
**Problem solved:** Enable wake-word detection and offline speech command recognition on resource-constrained ESP32/ESP32-S3 microcontrollers without cloud connectivity. Provides WakeNet (low-memory wake-word engine) and MultiNet (command recognition supporting up to 200 Chinese/English commands without model retraining).
**How it works:** ESP-Skainet is an Espressif SDK built on top of ESP-IDF (the ESP32/ESP32-S3 framework) that integrates pre-trained neural-network models for speech tasks: WakeNet for wake-word detection and MultiNet for command classification. It includes an Audio Front-End (AFE) module that chains acoustic echo cancellation (AEC), voice activity detection (VAD), blind source separation (BSS), and noise suppression (NS). The code is C-based, runs on Xtensa cores (ESP32) and RISC-V cores (ESP32-S3), and accepts audio input from microphones or PCM/WAV files. ESP32-S3 is recommended because it has AI instructions and octal-SPI PSRAM for larger models.
**Chinese specificity:** Espressif Systems (Shanghai) designed the ESP32 and ESP32-S3 SoCs. ESP-Skainet's WakeNet engine includes pre-trained wake words for Alexa, Tmall Genie (天猫精灵), and XiaoAI Assistant (小爱同学), reflecting localization to Chinese voice-interface use cases.
**Western equivalent:** Amazon Alexa Voice Service SDK (Amazon), Google Speech-to-Text on-device models (Google), Porcupine wake-word engine (Picovoice)
**Maturity:** Active (★ 25 on Gitee, 11 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-skainet
---
