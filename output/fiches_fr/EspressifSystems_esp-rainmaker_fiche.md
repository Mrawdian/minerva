---
## EspressifSystems/esp-rainmaker
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 55/100
**Problème résolu :** Fournit le contrôle et la surveillance des appareils à distance pour les produits basés sur ESP32 sans configuration cloud manuelle. Abstrait l'approvisionnement appareil-vers-cloud, l'enregistrement et l'envoi de commandes en temps réel via un backend géré.
**Comment ça marche :** Bibliothèque firmware agent (C, dans le dépôt esp-rainmaker) qui s'exécute sur les variantes ESP32 et communique avec le backend RainMaker Cloud d'Espressif via MQTT/HTTPS pour l'approvisionnement et le contrôle à distance. Le firmware de l'appareil définit des paramètres et appareils personnalisés (lumières, thermostats, etc.) ; le cloud et les applications mobiles (iOS/Android) affichent dynamiquement l'interface utilisateur sans configuration côté serveur. Dépend d'ESP-IDF (le SDK ESP32) et intègre des composants pour MQTT, TLS et les protocoles d'enregistrement en tant que sous-modules git. Prend en charge ESP32, ESP32-S2, ESP32-S3, ESP32-C2, ESP32-C3, ESP32-C6, ESP32-H2 et ESP32-C5 (aperçu).
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) a conçu tous les SoC pris en charge : dual-core Xtensa LX6 ou LX7 (ESP32/séries S) et RISC-V simple/dual-core (séries C/H/C5), tous avec Wi-Fi 4 et Bluetooth LE intégrés sauf ESP32-H2 et ESP32-P4. RainMaker Cloud est le backend géré propriétaire d'Espressif pour son écosystème de puces.
**Équivalent occidental :** Amazon FreeRTOS, Golioth, Azure IoT Hub SDK (Microsoft)
**Maturité :** Actif (★ 11 sur Gitee, mis à jour 2026-12)
**Langue :** Anglais
**Gitee :** https://gitee.com/EspressifSystems/esp-rainmaker
---
