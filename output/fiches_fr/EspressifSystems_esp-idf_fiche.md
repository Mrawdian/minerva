---
## EspressifSystems/esp-idf [MODIFIÉ]
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 89/100
**Problème résolu :** Fournir un SDK unifié et un système de compilation pour développer des micrologiciels sur la famille de SoCs ESP32 d'Espressif (MCUs Wi-Fi/Bluetooth avec cœurs Xtensa ou RISC-V). Abstrait les différences matérielles et les pilotes périphériques dans une API cohérente.
**Comment ça marche :** ESP-IDF est un framework de compilation basé sur CMake écrit en Python et C, intégrant un port FreeRTOS, des pilotes HAL et des intergiciels (piles TLS, HTTP, Bluetooth, Wi-Fi). Il supporte l'ESP32 (Xtensa LX6 double cœur, Wi-Fi 4 + BLE 4.2), ESP32-S2 (Xtensa LX7 simple cœur, Wi-Fi 4), ESP32-S3 (Xtensa LX7 double cœur, Wi-Fi 4 + BLE 5), ESP32-C3/C6/H2 (variantes RISC-V avec Wi-Fi 6 ou 802.15.4 sur certains modèles), et ESP32-P4 (RISC-V double cœur, sans radio). S'exécute sur Windows, Linux et macOS ; chaque série de puce dispose d'une documentation spécifique à la version.
**Spécificité chinoise :** ESP-IDF est le SDK officiel d'Espressif Systems (Shanghai, fabless) pour sa famille propriétaire ESP32, qui domine le marché chinois de l'IoT et de l'embarqué. Le dépôt Gitee est un miroir officiel ; le développement actif se déroule sur GitHub.
**Équivalent occidental :** Zephyr (Linux Foundation), Nordic nRF Connect SDK, STM32Cube (STMicroelectronics)
**Maturité :** Stable (★ 901 sur Gitee, 397 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-idf
---
