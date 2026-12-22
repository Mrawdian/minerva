---
## EspressifSystems/esp-drone
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 73/100
**Problème résolu :** Fournit un firmware de contrôle de vol et une conception matérielle pour des drones miniatures basés sur Espressif ESP32/ESP32-S2, avec téléopération Wi-Fi et contrôle par application mobile, dérivé du projet open-source Crazyflie.
**Comment ça marche :** Le contrôleur de vol principal est porté depuis Crazyflie (GPL-3.0) et s'exécute sur ESP32-S2 single-core (Xtensa LX7, Wi-Fi 4) ou ESP32 dual-core (Xtensa LX6, Wi-Fi 4 + Bluetooth 4.2). La commande est assurée via des applications iOS/Android ou manette de jeu sur Wi-Fi ; les cartes d'extension optionnelles ajoutent des capteurs baromètre/flux optique pour les modes de maintien d'altitude et de maintien de position. Les cibles de compilation visent ESP-IDF v5.5 et v6.1, avec support expérimental pour ESP32-S31 et ESP32-P4 (RISC-V).
**Spécificité chinoise :** Espressif Systems (Shanghai) conçoit les MCU Xtensa ESP32/ESP32-S2 qui forment la plateforme de calcul centrale du drone. Le projet intègre le framework ESP-IDF open-source d'Espressif en tant que SDK de développement principal.
**Équivalent occidental :** Crazyflie Firmware (Bitcraze), ArduCopter (ArduPilot Foundation)
**Maturité :** Actif (★ 65 sur Gitee, 23 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-drone
---
