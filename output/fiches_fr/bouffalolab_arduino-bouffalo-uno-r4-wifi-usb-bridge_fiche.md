---
## bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
**Type :** Board Support Package
**Domaine :** IoT
**Score de pertinence :** 69/100
**Problème résolu :** Permettre à Arduino UNO R4 WiFi (MCU RA4M1 associé à un coprocesseur sans fil BL616CL) de communiquer avec le BL616CL via série USB et d'exposer une interface compatible WiFiS3, tout en prenant en charge BLE via ArduinoBLE et le débogage CMSIS-DAP sur une seule connexion USB.
**Comment ça marche :** L'application pont s'exécute sur le BL616CL (MCU sans fil RISC-V Bouffalo Lab avec Wi-Fi 6 + BLE + Zigbee) et communique avec le RA4M1 (MCU d'application ARM Cortex-M4 Renesas) via série. Elle multiplexe le trafic USB pour les E/S série de l'hôte, le transport HCI BLE via des commandes AT, le HID USB propriétaire et le protocole de débogage CMSIS-DAP. Le croquis utilisateur RA4M1 est lié aux bibliothèques WiFiS3 et ArduinoBLE, qui invoquent le micrologiciel pont pour gérer les opérations réseau et Bluetooth. Écrit en C/C++ ; dépend de l'IDE Arduino/CLI, de la plateforme UNO R4 Renesas et des versions correspondantes des paquets de plateforme arduino-bl.
**Spécificité chinoise :** Bouffalo Lab (fabless indépendant à Nankin) fabrique le MCU sans fil BL616CL utilisé dans ce pont. Le projet intègre un SoC sans fil RISC-V Bouffalo avec une carte Renesas compatible Arduino pour fournir des piles Wi-Fi et BLE ouvertes à l'écosystème Arduino.
**Équivalent occidental :** Micrologiciel pont Arduino MKR WiFi 1010 (Arduino), interface de coprocesseur Nordic nRF5340 DK (Nordic Semiconductor)
**Maturité :** Actif (mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
---
