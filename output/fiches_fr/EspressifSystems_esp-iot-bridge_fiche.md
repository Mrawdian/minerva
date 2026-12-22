---
## EspressifSystems/esp-iot-bridge
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 60/100
**Problème résolu :** Fournit un framework pour que les SoCs ESP32 et de la série ESP32-C/H/P fonctionnent comme des ponts réseau, en traduisant entre plusieurs interfaces (SPI, SDIO, USB, Wi-Fi, Ethernet) et en permettant aux appareils sans connectivité réseau native d'accéder à Internet via la connexion du pont.
**Comment ça marche :** La solution comprend des composants IoT-Bridge réutilisables (disponibles dans le répertoire components/) et des exemples d'applications démontrant des scénarios courants : routeur Wi-Fi, émulation NIC sans fil/filaire sur USB/SPI/SDIO, point d'accès 4G et configurations d'hôte MCU. Écrite en C, elle exploite le SDK ESP-IDF et supporte plusieurs variantes ESP32 (ESP32, C2, C3, C5, C6, C61, S2, S3, S31, P4) avec les valeurs par défaut de sdkconfig par cible. Le mode hôte-MCU permet à un ESP32 d'agir comme maître SPI/SDIO interfaçant avec un autre ESP32 (ou esclave similaire) fournissant la connectivité WAN.
**Spécificité chinoise :** Espressif Systems (Shanghai) est le concepteur fabless de la famille ESP32 (cœurs Xtensa et RISC-V) ; ce dépôt fournit des implémentations de référence pour les SoCs ESP32 et de la série ESP32-C/H/P servant de ponts réseau dans les déploiements IoT.
**Équivalent occidental :** Projets Raspberry Pi Pico W avec fonctionnalité de pont réseau (Raspberry Pi), exemples de connectivité IoT Arduino MKR (Arduino), démos de pont réseau nRF5340 DK (Nordic Semiconductor)
**Maturité :** Actif (★ 10 sur Gitee, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-iot-bridge
---
