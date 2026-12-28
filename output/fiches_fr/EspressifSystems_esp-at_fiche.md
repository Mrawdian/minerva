---
## EspressifSystems/esp-at [MODIFIÉ]
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 73/100
**Problème résolu :** Fournir une interface de commandes AT standardisée pour l'intégration rapide des SoCs Wi-Fi et Bluetooth d'Espressif dans les systèmes hôtes sans nécessiter de développement firmware approfondi. Réduit le délai de mise sur le marché pour les produits ayant besoin de connectivité sans fil comme module complémentaire.
**Comment ça marche :** ESP-AT est un framework de commandes exécuté directement sur les SoCs Espressif (ESP32, ESP32-C3, ESP32-C5, ESP32-C6, ESP32-C61, ESP32-S2). Il expose les fonctionnalités Wi-Fi, Bluetooth et TCP/IP par des commandes AT série, permettant à un hôte peu gourmand en ressources (MCU ou Linux embarqué) de contrôler le module radio via UART. Construit sur ESP-IDF et ESP8266_RTOS_SDK, écrit en C. Cible les variantes simple cœur (Xtensa LX7, RISC-V) et double cœur (Xtensa LX6, RISC-V). Supporte Windows, Linux, macOS pour les outils.
**Spécificité chinoise :** Espressif Systems (Shanghai) conçoit la famille de SoCs Wi-Fi 4 et Bluetooth ESP32 et maintient ESP-AT comme framework de commandes officiel pour ces puces. Ce projet permet l'intégration des radios Espressif dans les produits en Chine et mondialement.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), SimpleLink SDK, Pico SDK (Raspberry Pi)
**Maturité :** Actif (★ 51 sur Gitee, 4 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-at
---
