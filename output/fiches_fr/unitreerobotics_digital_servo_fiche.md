---
## unitreerobotics/digital_servo
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir des implémentations de référence (firmware Python et STM32) pour contrôler les servomoteurs articulaires sans balais Unitree J288/S288 via un bus série TTL half-duplex, éliminant la nécessité de rétro-ingénierie du protocole de communication propriétaire.
**Comment ça marche :** Le dépôt contient deux implémentations indépendantes du même protocole de contrôle de servomoteur : un module Python avec terminal série pour les tests et le débogage basés sur PC, et un projet de firmware basé sur HAL STM32F413RGT6 (Keil MDK) pour l'intégration embarquée. Les deux partagent une spécification de protocole (8N1, 6 Mbps half-duplex TTL, paquets de contrôle de 20 octets avec CRC32) documentée dans specs/protocol.md. Le protocole définit les en-têtes de paquets, les champs de mode, l'encodage des paramètres avec conversion virgule fixe, et un rapport de réduction de 288,35:1.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go1, Go2, B1, B2), des humanoïdes (H1, G1) et le bras Z1 avec des servomoteurs articulaires sans balais propriétaires ; ce dépôt fournit des exemples de communication officiels pour l'intégration avec leurs actionneurs numériques de servos J288/S288.
**Équivalent occidental :** Bibliothèque de protocole Dynamixel (ROBOTIS), exemples de pilotes de moteurs pas à pas/servomoteurs Arduino (Arduino), pile de contrôle ROS avec abstractions hardware_interface (Open Robotics)
**Maturité :** Actif (★ 9, 3 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/digital_servo
---
