---
## EspressifSystems/esp-rainmaker
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 55/100
**Problème résolu :** Fournit un SDK firmware et un système d'approvisionnement connecté au cloud pour les appareils ESP32 permettant le contrôle et la surveillance à distance sans configuration cloud manuelle. Abstrait la définition des appareils et la gestion des paramètres de sorte que les applications téléphoniques puissent générer dynamiquement l'interface utilisateur en fonction des capacités déclarées par le firmware.
**Comment ça marche :** ESP RainMaker est une bibliothèque d'agent firmware (langage C, construite sur ESP-IDF) qui s'exécute sur les SoCs de la série ESP32 (cœurs Xtensa et cœurs RISC-V sur les variantes ESP32-C/H). Elle inclut un service de réclamation pour l'approvisionnement en identifiants, communique avec le backend RainMaker Cloud hébergé par Espressif, et fonctionne avec les applications compagnon Android/iOS. Le dépôt utilise des sous-modules git pour gérer les dépendances et nécessite ESP-IDF 4.1 ou version ultérieure ; les exemples démontrent les modèles d'intégration pour les pilotes d'appareils et les définitions de paramètres.
**Spécificité chinoise :** Espressif Systems (Shanghai) a conçu les familles ESP32 et ESP32-C6/H2/C5 autour desquelles ce framework est construit ; la solution cible ces SoCs Espressif et achemine toute la connectivité appareil-cloud via le service RainMaker Cloud d'Espressif.
**Équivalent occidental :** AWS IoT Device SDK (Amazon), Azure IoT SDK (Microsoft), bibliothèques Google Cloud IoT Core (Google)
**Maturité :** Actif (★ 11 sur Gitee, mis à jour 2026-12)
**Langue :** Anglais
**Gitee :** https://gitee.com/EspressifSystems/esp-rainmaker
---
