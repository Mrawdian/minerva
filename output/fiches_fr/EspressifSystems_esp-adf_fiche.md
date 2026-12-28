---
## EspressifSystems/esp-adf [MODIFIÉ]
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 74/100
**Problème résolu :** Fournir un framework d'application haut niveau pour les produits audio, vidéo et IoT sur ESP32/ESP32-S2 qui abstrait les détails de bas niveau d'ESP-IDF. ADF v3.0 redéfinit l'architecture autour d'un pipeline médias modulaire (ESP-GMF) et de services orientés produits (playlist, surveillance de batterie, OTA) avec support multilingue (C/C++, MicroPython, Arduino).
**Comment ça marche :** ESP-ADF se superpose à ESP-IDF (v5.5.2+) et utilise ESP-GMF comme framework multimédia central pour les pipelines de lecture audio/vidéo. Il fournit des composants modulaires et autonomes (par exemple gestionnaire de playlist) appelables via le protocole Model Context Protocol (MCP) pour une intégration facile dans les produits. Les cibles supportées sont les SoC d'Espressif basés sur Xtensa : ESP32 et ESP32-S2 (et par extension, les autres variantes ESP32). Les langages de développement incluent C/C++, MicroPython et Arduino ; le framework est optimisé pour une surcharge mémoire et CPU faible sur les microcontrôleurs aux ressources limitées.
**Spécificité chinoise :** Espressif Systems (Shanghai) conçoit les SoC ESP32 et ESP32-S2 (microcontrôleurs Xtensa Bluetooth/Wi-Fi) ; ESP-ADF est le framework officiel d'Espressif pour les applications audio/vidéo/IoT sur ces puces.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics)
**Maturité :** Actif (★ 76 sur Gitee, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-adf
---
