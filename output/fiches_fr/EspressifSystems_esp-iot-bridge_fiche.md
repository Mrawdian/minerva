---
## EspressifSystems/esp-iot-bridge
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 60/100
**Problème résolu :** Permettre aux microcontrôleurs Espressif (série ESP32) de relier plusieurs interfaces réseau—SPI, SDIO, USB, Wi-Fi, Ethernet et cellulaire—afin que les appareils edge puissent fonctionner comme passerelles réseau ou adaptateurs réseau sans fil/filaire pour les hôtes en aval (PC, MCU, appareils mobiles).
**Comment ça marche :** ESP-IoT-Bridge est un framework firmware basé sur des composants fonctionnant sur les microcontrôleurs dual-core Xtensa LX6/LX7 ou RISC-V d'Espressif (ESP32, ESP32-S2/S3, ESP32-C2/C3/C5/C6, ESP32-P4). Il implémente la logique de traduction de protocoles et de pontage en C au-dessus d'ESP-IDF (le SDK du fournisseur) ; les exemples incluent le mode routeur Wi-Fi, l'émulation d'interfaces réseau USB/SPI/SDIO et l'agrégation de modem 4G. Le framework fournit les valeurs par défaut sdkconfig par cible et des exemples modulaires pour le prototypage rapide.
**Spécificité chinoise :** Espressif Systems (Shanghai) conçoit la famille ESP32 de microcontrôleurs Wi-Fi 4 et Bluetooth ; ce framework est la solution de pontage de première partie optimisée pour les MCU Xtensa et RISC-V d'Espressif et leurs périphériques Wi-Fi/Ethernet/USB.
**Équivalent occidental :** Zephyr avec le sous-système de mise en réseau (Linux Foundation), nRF Connect SDK (Nordic Semiconductor), STM32Cube avec MCU Expansion Package (STMicroelectronics)
**Maturité :** Actif (★ 10 sur Gitee, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-iot-bridge
---
