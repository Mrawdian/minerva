---
## EspressifSystems/esp-skainet
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 75/100
**Problem solved:** Enable wake word detection and speech command recognition on resource-constrained ESP32/ESP32-S3 microcontrollers without cloud connectivity. Provides offline inference for detecting custom wake words (e.g. 'Alexa', 'Hi ESP') and 200+ speech commands in Chinese/English with integrated audio preprocessing (AEC, VAD, noise suppression).
**How it works:** ESP-Skainet is a C/C++ framework built on top of the ESP-IDF RTOS for ESP32 series. Core components include WakeNet (wake word detection engine), MultiNet (command recognition model), and Audio Front-End (AFE) module implementing AEC, VAD, BSS, and NS via fixed-point DSP. Models are deployed as quantized TensorFlow Lite or proprietary binary weights. Audio input streams from integrated PDM/I2S microphones or file storage (flash/SD card); output via serial/UART or local callbacks. Requires ESP-IDF toolchain and optionally ESP-SR documentation for model customization.
**Chinese specificity:** Espressif Systems (Shanghai) is the fabless SoC vendor behind ESP32/ESP32-S3; this framework is part of Espressif's official speech recognition stack. Project targets Chinese voice assistants ('天猫精灵', 'Xiaomi') and Chinese command vocabularies as primary use cases. AFE qualified for Amazon Alexa Built-in certification, indicating compliance with international audio front-end standards rather than Chinese-specific ones.
**Western equivalent:** Amazon Alexa Voice Service (AVS) Device SDK (C++, cloud-first), Edge Impulse ML (quantization and embedded deployment), Mozilla DeepSpeech (now discontinued), Mycroft OpenVoiceOS (open-source voice assistant, cloud optional)
**Maturity:** Active (★ 25, 11 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/EspressifSystems/esp-skainet
---
