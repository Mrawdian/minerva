---
## EspressifSystems/esp-at
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 73/100
**Problème résolu :** Fournir une interface de commandes AT standard (protocole Hayes) sur UART/SPI pour les SoC Wi-Fi et Bluetooth d'Espressif, permettant aux microcontrôleurs hôtes aux ressources limitées de déléguer la connectivité sans fil sans exécuter un SDK complet. Permet l'intégration de modules de la famille ESP32 dans les produits embarqués existants via des commandes texte simples.
**Comment ça marche :** ESP-AT est un cadre d'application firmware construit au-dessus d'ESP-IDF (pour les variantes ESP32) et ESP8266_RTOS_SDK. Le firmware implémente un analyseur de commandes AT de style Hayes et un gestionnaire de protocole qui s'exécute sur le SoC Espressif lui-même, exposant les capacités Wi-Fi, Bluetooth et 802.15.4 (selon la puce) à un processeur hôte sur UART ou SPI. Cibles supportées : ESP8266 (Xtensa L106), ESP32/ESP32-S2 (Xtensa LX6/LX7), ESP32-C2/C3/C5/C6/C61 (RISC-V). Les versions v4.2.0.0, v5.0.1.0, v5.1.0.0 suivent la compatibilité des SoC. Le code source et les artefacts de compilation sont hébergés sur GitHub/Gitee.
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) conçoit les SoC de la famille ESP32 et maintient ce cadre firmware officiel. ESP-AT cible spécifiquement les SoC Wi-Fi 4 d'Espressif (ESP32, ESP32-S2, ESP32-C2/C3) et Wi-Fi 6 (ESP32-C6) d'Espressif, ainsi que les sous-systèmes radio Bluetooth et 802.15.4 intégrés dans ces puces.
**Équivalent occidental :** nRF Connect SDK avec extension de commandes AT (Nordic Semiconductor), bibliothèques Arduino WiFi/Bluetooth pour la communication hôte-module sur port série (Projet Arduino). Aucun — ESP-AT est un cadre firmware spécifique au fournisseur ; les équivalents occidentaux intègrent généralement le SDK complet sur le microcontrôleur hôte plutôt que de déléguer via des commandes AT
**Maturité :** Actif (★ 51 sur Gitee, 4 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-at
---
