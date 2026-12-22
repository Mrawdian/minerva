---
## EspressifSystems/esp-adf
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 74/100
**Problème résolu :** Fournir un framework d'application haut niveau pour les produits audio, vidéo et IoT sur ESP32 et ESP32-S2, en abstrayant les détails bas niveau d'ESP-IDF avec des services modulaires orientés produit (lecture audio/vidéo, surveillance de batterie, OTA). ADF v3.0 redesigne complètement l'architecture autour d'un General Multimedia Framework (ESP-GMF) pour réduire la consommation de ressources et permettre le développement multiplateforme (MicroPython, Arduino, C/C++).
**Comment ça marche :** ESP-ADF est construit au-dessus d'ESP-IDF (v5.5.2+) et intègre l'ESP-GMF (General Multimedia Framework) comme pipeline média central. Il offre des composants fonctionnels autonomes (playlist, gestionnaire de carte) et des services modulaires (lecture audio, lecture vidéo, Wi-Fi, surveillance de batterie) appelables via Model Context Protocol (MCP). Les langages de développement incluent C/C++, MicroPython et Arduino. Le framework cible les ESP32 et ESP32-S2 basés sur Xtensa d'Espressif (monocœur/double cœur Xtensa LX6/LX7, Wi-Fi 4, avec ou sans Bluetooth 4.2/5).
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) conçoit les SoC ESP32 et ESP32-S2 que l'ESP-ADF cible exclusivement. Il s'agit du framework officiel d'application audio/vidéo/IoT d'Espressif couche au-dessus de leur SDK ESP-IDF propriétaire.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr (Linux Foundation)
**Maturité :** Actif (★ 75 sur Gitee, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-adf
---
