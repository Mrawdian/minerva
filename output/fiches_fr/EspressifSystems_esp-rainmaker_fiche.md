---
## EspressifSystems/esp-rainmaker
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 55/100
**Problème résolu :** Fournir un framework firmware pour appareils ESP32 permettant le contrôle à distance et la surveillance via un backend cloud sans nécessiter de configuration côté cloud ; l'agent gère la définition de l'appareil, la gestion des paramètres et la fourniture de la connectivité cloud.
**Comment ça marche :** ESP RainMaker est une bibliothèque agent firmware (langage C, open-source Apache-2.0) qui s'exécute sur les SoCs série ESP32 (variantes Xtensa LX6/LX7 et RISC-V : ESP32, ESP32-S2, ESP32-S3, ESP32-C2, ESP32-C3, ESP32-C6, ESP32-H2, etc.) et s'intègre à ESP-IDF. L'agent expose les métadonnées d'appareil et les paramètres à un backend cloud (RainMaker Cloud), gère la fourniture Wi-Fi/Bluetooth via un service d'enregistrement, et permet aux applications téléphoniques (iOS/Android) de générer dynamiquement l'interface utilisateur de contrôle à distance. Les dépendances sont récupérées via des sous-modules Git récursifs ; la base de code nécessite ESP-IDF 4.1 ou version ultérieure.
**Spécificité chinoise :** Espressif (Shanghai, fabless) conçoit la famille ESP32 et maintient cette implémentation de référence ; l'agent cible toutes les variantes ESP32 actuelles comme cas d'usage principal.
**Équivalent occidental :** nRF Cloud SDK (Nordic Semiconductor), AWS IoT Embedded C SDK (Amazon), Azure IoT Embedded SDK (Microsoft)
**Maturité :** Actif (★ 11 sur Gitee, mis à jour 2026-12)
**Langue :** Anglais
**Gitee :** https://gitee.com/EspressifSystems/esp-rainmaker
---
