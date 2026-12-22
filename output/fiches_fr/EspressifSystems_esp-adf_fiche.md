---
## EspressifSystems/esp-adf
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 74/100
**Problème résolu :** Fournit un framework d'application orienté produit pour le développement audio et vidéo ESP32/ESP32-S2, encapsulant les composants bas niveau ESP-IDF (OS, pilotes, pile réseau) en services réutilisables (lecture audio, lecture vidéo, surveillance batterie, OTA) appelables via le Model Context Protocol.
**Comment ça marche :** ADF v3.0 repose sur ESP-IDF v5.5.2+, restructurant le pipeline médias autour d'ESP-GMF (General Multimedia Framework) et proposant des modules fonctionnels autonomes (playlist, gestionnaire de carte). Les services sont exposés via MCP et appelables depuis C/C++, MicroPython et Arduino. L'architecture se divise en services produits modulaires (Wi-Fi, codecs audio/vidéo, gestion batterie) plutôt que des composants monolithiques.
**Spécificité chinoise :** Espressif Systems (Shanghai) est le fabricant de la famille de SoC ESP8266/ESP32 ; ce framework est la couche application haut niveau officielle du silicium propre à Espressif, ce dépôt Gitee servant de miroir pour la Chine continentale synchronisé à partir de GitHub.
**Équivalent occidental :** Zephyr RTOS avec sous-systèmes audio, pile FreeRTOS + TinyALSA, intégration STMicroelectronics STM32 AudioWeaver
**Maturité :** Actif (★ 75, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-adf
---
