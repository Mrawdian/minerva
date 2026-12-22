---
## EspressifSystems/esp-iot-bridge
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Permettre aux SoCs Espressif (ESP32 et variantes) de fonctionner comme ponts réseau reliant plusieurs types d'interfaces (SPI, SDIO, USB, Wi-Fi, Ethernet, cellulaire) pour fournir un accès Internet transparent aux hôtes ou autres appareils en réseau.
**Comment ça marche :** La solution implémente un cadre de pont écrit en C pour ESP-IDF (Espressif IoT Development Framework), avec des composants modulaires traitant la conversion de protocoles entre différentes interfaces physiques (modes hôte SPI/SDIO/USB, Wi-Fi SoftAP/station, MAC Ethernet, intégration du modem cellulaire). Les exemples de référence couvrent l'émulation de routeur, l'exposition de NIC sans fil (USB/SPI/SDIO), la passerelle câblée, le point d'accès 4G et les scénarios hôte-MCU. Les valeurs par défaut sdkconfig par cible prennent en charge les variantes ESP32, C2, C3, C5, C6, C61, S2, S3, S31 et P4.
**Spécificité chinoise :** Espressif Systems (乐鑫, fournisseur de SoCs basé à Shanghai) maintient ceci comme l'implémentation de référence officielle pour son écosystème ESP32 sur le miroir Gitee synchronisé ; directement lié aux partenariats de modems cellulaires d'Espressif et au positionnement de l'IoT industriel en Chine.
**Équivalent occidental :** OpenWrt (routeur/pont Wi-Fi générique sur SoCs standards), Android Tethering Stack (pont cellulaire), mais aucun projet occidental unique ciblant la même abstraction de pont multi-interface centrée sur les MCU sur SPI/SDIO/USB/cellulaire dans un seul micrologiciel.
**Maturité :** Actif (★ 10, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-iot-bridge
---
