---
## EspressifSystems/ESP8266_RTOS_SDK
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 87/100
**Problème résolu :** Fournit un SDK RTOS hérité pour le microcontrôleur Wi-Fi Xtensa single-core ESP8266. Le dépôt maintient l'API et les pilotes spécifiques à l'ESP8266, bien qu'Espressif envisage une migration éventuelle vers le framework ESP-IDF unifié après v3.0.
**Comment ça marche :** ESP8266_RTOS_SDK est le SDK officiel de l'ESP8266 d'Espressif (single-core Xtensa L106, Wi-Fi 4). Il inclut une branche master pour l'intégration et des branches de publication pour les correctifs de production. Le dépôt regroupe FreeRTOS, lwIP, mbedTLS, SPIFFS et d'autres bibliothèques tierces ; la compilation nécessite la chaîne d'outils GCC Xtensa LX106 (v4.8.5 pour SDK <3.0, v8.4.0 pour v3.0+). Le développement utilise un système de compilation basé sur Makefile (make menuconfig). V3.0 adoptera la structure du framework esp-idf pour s'aligner avec l'écosystème multi-core ESP32.
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) a conçu l'ESP8266 et maintient ce SDK open-source. L'ESP8266 est omniprésent dans les projets IoT et de loisir chinois ; ce dépôt est la source canonique pour le développement de firmware sur la puce.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr (Linux Foundation)
**Maturité :** Actif (★ 101 sur Gitee, 67 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/ESP8266_RTOS_SDK
---
