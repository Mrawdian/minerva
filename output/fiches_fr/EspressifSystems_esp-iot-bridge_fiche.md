---
## EspressifSystems/esp-iot-bridge
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 60/100
**Problème résolu :** Fournit un framework permettant aux puces ESP32 de fonctionner comme passerelles réseau, acheminant de manière transparente le trafic entre plusieurs interfaces (Wi-Fi, Ethernet, USB, SPI, SDIO) pour permettre aux appareils IoT de partager la connectivité internet avec des hôtes ou d'agir comme points d'accès cellulaires/sans fil.
**Comment ça marche :** ESP-IoT-Bridge est un framework basé sur ESP-IDF offrant une architecture de composants réutilisables (`iot_bridge`) combinée à des applications exemple. Il supporte plusieurs scénarios de double connectivité : un appareil se connecte via une interface (p. ex. Wi-Fi ou Ethernet vers le WAN) tandis que les hôtes se connectent via une autre (USB, SPI, SDIO, ou Wi-Fi SoftAP). Les exemples ciblent ESP32, ESP32-C2, C3, C5, C6, C61, S2, S3, S31, et P4 (tous cœurs Xtensa ou RISC-V Espressif). Il intègre des modules optionnels tels que Wi-Fi Mesh Lite et Rainmaker, et gère le pontage de modems 4G via des modules cellulaires.
**Spécificité chinoise :** Espressif Systems (Shanghai) conçoit la famille de SoCs ESP32 (cœurs Xtensa et RISC-V avec radios Wi-Fi, Bluetooth et 802.15.4). Ce framework est spécifiquement optimisé pour le portefeuille de puces d'Espressif, y compris les appareils plus récents comme l'ESP32-P4 (RISC-V, compatible Ethernet) et l'ESP32-C6 (Wi-Fi 6).
**Équivalent occidental :** OpenThread Border Router (Google), exemples nRF5340 DK avec pontage réseau, exemples Zephyr pour la connectivité multi-interfaces (Linux Foundation)
**Maturité :** Actif (★ 10 sur Gitee, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-iot-bridge
---
