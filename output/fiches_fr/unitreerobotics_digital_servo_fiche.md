---
## unitreerobotics/digital_servo
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir des implémentations de référence pour le protocole de communication du servo numérique Unitree J288/S288, permettant les tests basés sur PC via Python et l'intégration STM32 embarquée sans outils propriétaires du fournisseur.
**Comment ça marche :** Le référentiel contient deux implémentations indépendantes : un terminal série Python (basé sur PC) pour le débogage et les tests, et un projet Keil MDK STM32F413RGT6 pour l'intégration embarquée. Les deux suivent le protocole TTL semi-duplex partagé (8N1, 6 Mbps) avec des paquets de contrôle de 20 octets et des paquets de rétroaction de 26 octets, documentés dans protocol.md. La cible STM32 utilise ARM Cortex-M4 avec intégration du pilote HAL.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit des actionneurs articulaires sans balais ; les servos numériques J288 et S288 sont des actionneurs propriétaires Unitree utilisés dans leurs plates-formes robotiques (quadrupèdes, humanoïdes et bras robotiques).
**Équivalent occidental :** Aucun — aucun équivalent non-chinois identifié
**Maturité :** Actif (★ 9, 3 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/digital_servo
---
