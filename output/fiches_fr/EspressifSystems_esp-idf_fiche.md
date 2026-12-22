---
## EspressifSystems/esp-idf
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 89/100
**Problème résolu :** Fournit un framework de développement et un système de compilation pour la programmation des SoCs Espressif ESP32 et ESP32-S2, incluant le bootloader, la génération de table de partition et les utilitaires de programmation. Abstrait l'accès aux registres spécifiques au matériel et les pilotes de périphériques derrière une API C unifiée.
**Comment ça marche :** ESP-IDF est un framework basé sur CMake écrit en C avec des scripts de compilation Python (idf.py). Les composants principaux incluent le noyau FreeRTOS, la pile TCP/IP lwIP, mbedTLS pour la cryptographie, et les pilotes de périphériques (SPI, UART, GPIO, ADC, BLE/WiFi MAC). Supporte la compilation croisée pour les hôtes Windows, Linux et macOS. Architecture modulaire avec sous-modules git (esp-idf-cxx pour les liaisons C++, esp-bluedroid pour Bluetooth, esp-wifi pour la MAC IEEE 802.11). Les modèles de projet et les exemples illustrent les motifs IoT typiques.
**Spécificité chinoise :** Espressif Systems (Shanghai) est le fournisseur de SoCs sans fonderie concevant les puces ESP32/ESP32-S2 ; il s'agit du framework officiel. Le miroir Gitee est synchronisé quotidiennement depuis GitHub et dessert la communauté des développeurs chinois par commodité, mais le développement en amont reste sur GitHub.
**Équivalent occidental :** Zephyr (Linux Foundation), Arduino IDE avec paquets de plateforme, STM32CubeMX (STMicroelectronics)
**Maturité :** Stable (★ 900, 397 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-idf
---
