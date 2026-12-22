---
## EspressifSystems/ESP8266_RTOS_SDK
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 87/100
**Problème résolu :** Fournit un SDK basé sur RTOS pour le SoC Wi-Fi ESP8266, offrant le noyau FreeRTOS, la pile réseau lwIP et les pilotes périphériques comme alternative au SDK ESP8266 plus simple sans RTOS. Le projet effectue une transition vers un framework compatible esp-idf pour unifier l'expérience de développement ESP8266 et ESP32.
**Comment ça marche :** Construit sur FreeRTOS et lwIP, ciblant l'ESP8266 (cœur Xtensa LX106). Inclut les bibliothèques Wi-Fi, les pilotes périphériques et les bibliothèques système essentielles ; le système de compilation utilise make/menuconfig. La chaîne d'outils est xtensa-lx106-elf-gcc (versions 4.8.5 pour SDK <3.0, v8.4.0 pour v3.0+). Le SDK existe dans une branche master pour l'intégration et les branches de version pour la maintenance en production. v3.0 prévoit d'adopter l'architecture du framework esp-idf.
**Spécificité chinoise :** Espressif Systems (Shanghai) conçoit l'ESP8266 et distribue ce SDK officiel. Le référentiel est un miroir sur Gitee de l'original GitHub.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturité :** Actif (★ 101 sur Gitee, 67 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/ESP8266_RTOS_SDK
---
