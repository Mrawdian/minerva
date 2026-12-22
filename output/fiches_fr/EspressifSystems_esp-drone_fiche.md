---
## EspressifSystems/esp-drone
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 73/100
**Problème résolu :** Fournit une pile de contrôle de vol légère et open-source pour microcontrôleurs ESP32/ESP32-S2 permettant de construire de petits drones autonomes avec télécommande Wi-Fi, répondant au besoin de plates-formes de drones abordables pour l'éducation STEAM sans dépendances de firmware propriétaire.
**Comment ça marche :** Construit sur ESP-IDF (branches v5.5 et v6.1) et porté à partir du noyau de firmware Crazyflie de Bitcraze (GPL-3.0). Les modes de vol incluent la stabilisation, le maintien d'altitude (nécessite des extensions de capteurs) et le maintien de position. Contrôle via Wi-Fi depuis les applications iOS/Android ou cfclient ; supporte l'entrée de manette ESP-NOW (ESP-BOX-3). Incorpore la bibliothèque DSP esp32-lin pour le traitement du signal. Cibles matérielles : ESP32, ESP32-S2, avec variantes expérimentales ESP32-S31 et ESP32-P4.
**Spécificité chinoise :** Espressif Systems (Shanghai) est le fournisseur original de jeux de puces pour la famille ESP32 ; ce projet est une implémentation de référence officielle pour l'utilisation éducative de drones sur ses propres SoC. Aucune intégration avec les services cloud chinois ou les API WeChat/Alipay ; les liens sont purement organisationnels (Espressif fabrique ces SoC dans un contexte de Chine continentale) et spécifiques au matériel.
**Équivalent occidental :** Bitcraze Crazyflie (firmware/matériel d'origine), ArduPilot (pile autopilote plus large mais non orientée ESP), PX4 (autopilote similaire mais plus complexe/de qualité aérospatiale)
**Maturité :** Actif (★ 65, 23 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-drone
---
