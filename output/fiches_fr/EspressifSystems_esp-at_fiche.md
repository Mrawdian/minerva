---
## EspressifSystems/esp-at
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 73/100
**Problème résolu :** Fournir une interface de commandes AT standardisée pour les SoCs ESP32 et ESP8266 d'Espressif afin de permettre aux plates-formes hôtes à ressources limitées (microcontrôleurs, systèmes embarqués) de contrôler la connectivité Wi-Fi et Bluetooth sans implémenter de piles TCP/IP complètes sur l'hôte.
**Comment ça marche :** ESP-AT est un framework de firmware de commandes AT construit sur ESP-IDF et ESP8266-RTOS-SDK, s'exécutant sur puce sur les SoCs ESP32-C2, ESP32-C3, ESP32-C5, ESP32-C6, ESP32-C61, ESP32 et ESP32-S2 (cœurs Xtensa et RISC-V). Le framework expose un grand ensemble de commandes via UART/SPI et gère Wi-Fi, Bluetooth, TCP/IP, DNS, TLS et les commandes personnalisées définies par l'utilisateur ; un microcontrôleur hôte envoie des commandes AT en ASCII et analyse les réponses texte. Écrit en C, il dépend d'ESP-IDF ou d'ESP8266-RTOS-SDK du fournisseur, et supporte Windows, Linux et macOS comme plates-formes de compilation.
**Spécificité chinoise :** Espressif Systems (Shanghai) est le concepteur sans usine des familles de SoCs ESP32 et ESP8266. Ce projet cible exclusivement les SoCs Wi-Fi et Bluetooth d'Espressif, qui sont largement déployés sur les marchés chinois de l'IoT et des appareils intelligents.
**Équivalent occidental :** Arduino AT Command Interpreter (Arduino), Support du pilote modem Arm Mbed OS AT-command (Arm Mbed), Jeu de commandes AT u-blox pour modules cellulaires (u-blox)
**Maturité :** Actif (★ 51 sur Gitee, 4 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-at
---
