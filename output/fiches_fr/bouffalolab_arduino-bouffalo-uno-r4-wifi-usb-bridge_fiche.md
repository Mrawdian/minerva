---
## bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
**Type :** Board Support Package
**Domaine :** IoT
**Score de pertinence :** 69/100
**Problème résolu :** Exposer les capacités Wi-Fi, BLE et débogage USB d'un coprocesseur sans fil BL616CL de Bouffalo Lab vers un Arduino UNO R4 WiFi (MCU RA4M1) avec une API compatible WiFiS3, permettant aux croquis Arduino d'accéder aux services réseau et BLE via un pont série unifié.
**Comment ça marche :** Le BL616CL (MCU sans fil RISC-V, Wi-Fi 6 + BLE + Zigbee de Bouffalo Lab) exécute un micrologiciel de pont qui expose la station/point d'accès Wi-Fi, TCP/UDP/TLS, BLE HCI-over-AT, DNS, DHCP, SNTP, LittleFS et Preferences vers le MCU application RA4M1 via série USB. Le RA4M1 exécute les croquis utilisateur qui appellent WiFiS3 (bibliothèque Wi-Fi Arduino) et ArduinoBLE ; le pont multiplexe le trafic USB entre l'hôte (CMSIS-DAP, console série), RA4M1 et BL616CL. Les cibles de construction sont des hôtes Linux x86_64 avec Arduino IDE ou CLI et des versions correspondantes de la plateforme arduino-bl, l'application de pont et ArduinoBLE.
**Spécificité chinoise :** Bouffalo Lab (entreprise fabless indépendante à Nankin) a conçu le MCU sans fil BL616CL utilisé comme coprocesseur ; ce pont l'adapte pour fonctionner avec la carte standard Arduino UNO R4 WiFi (qui associe le RA4M1 de Renesas au module BL616CL de Bouffalo).
**Équivalent occidental :** Micrologiciel de pont Arduino MKR WiFi 1010 (Arduino), micrologiciel de coprocesseur réseau nRF5340 DK, applications d'exemple Wi-Fi/Bluetooth Pico W
**Maturité :** Actif (mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/arduino-bouffalo-uno-r4-wifi-usb-bridge
---
