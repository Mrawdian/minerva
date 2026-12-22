---
## bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
**Type :** Board Support Package
**Domaine :** IoT
**Score de pertinence :** 69/100
**Problème résolu :** Fournit un pont microcode qui expose une API compatible WiFiS3 sur les connexions USB et série existantes de l'Arduino UNO R4 WiFi, en découplant la logique applicative sur le MCU RA4M1 de la gestion de la pile sans fil sur un coprocesseur BL616CL, tout en maintenant la compatibilité avec ArduinoBLE et les outils Arduino standard.
**Comment ça marche :** Le pont s'exécute en tant qu'application coprocesseur sur le MCU sans fil BL616CL, communiquant avec le MCU applicatif RA4M1 via USB série et transport de commandes AT. Il expose la sémantique de WiFiS3 (bibliothèque Arduino WiFi Renesas) et gère Wi-Fi (station/PA avec TCP, UDP, TLS, DNS, IPv6, multidiffusion), BLE HCI sur AT pour ArduinoBLE, SNTP, DHCP, LittleFS, stockage de Préférences et transport de débogage CMSIS-DAP. L'installation nécessite de faire correspondre les versions de la plate-forme arduino-bl, des paquets de dépendance et de l'application pont elle-même ; les compilations ciblent Linux x86_64 avec la chaîne d'outils de la plate-forme Renesas.
**Spécificité chinoise :** Hébergé sur Gitee/GitHub par bouffalolab (BouffaloLab, une division de semiconducteurs filiale d'Alibaba responsable des SoC RISC-V et Bluetooth Low Energy) ; le BL616CL est un MCU sans fil dual-cœur RISC-V BouffaloLab avec radio 2,4 GHz intégrée. Aucune conformité avec les normes chinoises citée ; le projet cible l'écosystème Arduino IDE et la carte officielle Arduino Renesas UNO R4 WiFi.
**Équivalent occidental :** Arduino WiFiNINA (Arduino/u-blox), Arduino MKR WiFi 1010 (Arduino/u-blox), Arduino Nano 33 IoT (Arduino/u-blox) — tous exposent les piles WiFi/BLE via un pont coprocesseur-to-MCU sur des cartes compatibles Arduino
**Maturité :** Actif (mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
---
