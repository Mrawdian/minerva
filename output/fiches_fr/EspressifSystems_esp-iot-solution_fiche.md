---
## EspressifSystems/esp-iot-solution
**Type :** Library
**Domaine :** Embarqué
**Score de pertinence :** 71/100
**Problème résolu :** Fournit une collection de pilotes de périphériques testés et de frameworks bas niveau pour les SoC de la série ESP32 afin d'accélérer le développement IoT sans réimplémenter les périphériques courants (capteurs, affichages, audio, actionneurs) et les aspects système (modes basse consommation, sécurité, stockage) à partir de zéro.
**Comment ça marche :** Construit comme une couche composant au-dessus d'ESP-IDF (framework officiel d'Espressif pour ESP32), écrit en C avec des pilotes de périphériques modulaires organisés par catégorie (capteurs, affichage, audio, entrée, actionneurs). Les dépendances incluent les versions ESP-IDF 4.4 à 5.3+ selon la branche de version ; cible ESP32 et les variantes SoC associées via l'écosystème officiel des cartes de développement. Les composants sont gérés via le gestionnaire de composants d'ESP-IDF en v2.0+.
**Spécificité chinoise :** Maintenu par Espressif Systems (乐鑫), concepteur fabless basé à Shanghai des familles de SoC ESP8266 et ESP32 largement utilisées dans la fabrication IoT chinoise ; cette bibliothèque est la collection officielle de pilotes et de frameworks fournie avec leur plateforme. Aucun lien formel avec les normes chinoises ou les services cloud au-delà de l'écosystème propre d'Espressif.
**Équivalent occidental :** Bibliothèques Arduino core, écosystème de pilotes Zephyr RTOS (Linux Foundation), Mbed OS (Arm), ESP-IDF propre à Espressif (que ceci étend plutôt que de remplacer).
**Maturité :** Actif (★ 43, 5 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-iot-solution
---
