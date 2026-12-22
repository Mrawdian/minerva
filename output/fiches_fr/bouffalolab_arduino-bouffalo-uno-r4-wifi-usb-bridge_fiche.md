---
## bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
**Type :** Board Support Package
**Domaine :** IoT
**Score de pertinence :** 69/100
**Problème résolu :** Établir une communication entre le microcontrôleur applicatif RA4M1 sur Arduino UNO R4 WiFi et un coprocesseur sans fil BL616CL, exposant une interface compatible WiFiS3 pour la connectivité Wi-Fi, BLE et USB sur une seule carte.
**Comment ça marche :** L'application bridge s'exécute sur le BL616CL (MCU sans fil RISC-V) et communique avec le RA4M1 (ARM Cortex-M4) via des commandes série/AT. Elle expose les modes station/AP Wi-Fi (TCP, UDP, TLS, DNS, IPv6, multicast), le transport HCI BLE sur AT, le stockage de fichiers LittleFS, les Préférences, les requêtes de temps SNTP, DHCP, USB HID et la prise en charge du débogage CMSIS-DAP. L'implémentation est en C/C++ et s'intègre à Arduino IDE et Arduino CLI via le package de plateforme arduino-bl.
**Spécificité chinoise :** Bouffalo Lab (société fabless indépendante à Nanjing) conçoit le BL616CL, un MCU sans fil Wi-Fi 6 + BLE + Zigbee avec des cœurs RISC-V, qui sert de coprocesseur sur la carte Arduino UNO R4 WiFi. Le firmware bridge cible cette famille de puces spécifique de Bouffalo Lab.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor) pour le bridging sans fil multi-cœur (Nordic Semiconductor), STM32Cube (STMicroelectronics) pour le bridging de MCU ARM (STMicroelectronics), firmware Arduino MKR WiFi 1010 (Arduino) — bien que ce soient des piles monolithiques plutôt que des bridges de coprocesseur
**Maturité :** Actif (mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
---
