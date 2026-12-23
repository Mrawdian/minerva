---
## EspressifSystems/esp-at [MODIFIÉ]
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 73/100
**Problème résolu :** Fournir une interface de commandes AT normalisée pour les SoCs Espressif afin de permettre aux microcontrôleurs hôtes disposant de ressources minimales de communiquer avec la connectivité Wi-Fi et Bluetooth sans implémenter de pilotes complets de pile wireless. Réduit la complexité d'intégration pour les systèmes embarqués ajoutant une capacité wireless via liaison série ou SPI.
**Comment ça marche :** ESP-AT est un framework firmware construit sur ESP-IDF (pour les familles ESP32) et ESP8266_RTOS_SDK (pour ESP8266). Il expose des commandes AT via UART/SPI qu'un MCU hôte peut envoyer pour contrôler les fonctions Wi-Fi, Bluetooth Classic, BLE et 802.15.4 sur le SoC Espressif cible (architecture Xtensa ou RISC-V selon la puce). Le framework inclut un analyseur de commandes, un gestionnaire de protocole et des hooks de personnalisation pour les commandes AT définies par l'utilisateur. Les images firmware sont pré-construites et mises à disposition pour ESP8266, ESP32, ESP32-S2, ESP32-C2/C3/C5/C6/C61 et sont développées en C avec documentation de support en anglais et mandarin.
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) conçoit les SoCs Wi-Fi et Bluetooth ESP32 et ESP32-C series construits sur des cœurs Xtensa et RISC-V ; ce framework AT est leur solution officielle pour intégrer ces puces comme modules wireless dans des systèmes hôtes externes, largement utilisée dans les applications IoT et industrielles chinoises.
**Équivalent occidental :** nRF Connect SDK avec couche de commandes AT (Nordic Semiconductor), firmware Arduino MKR WiFi AT (Arduino), pilote hôte TI CC3135 avec commandes AT
**Maturité :** Actif (★ 51 sur Gitee, 4 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-at
---
