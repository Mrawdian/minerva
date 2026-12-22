---
## unitreerobotics/dex1_1_service
**Type :** Driver
**Domaine :** Robotique
**Score de pertinence :** 57/100
**Problème résolu :** Expose la communication série avec la pince parallèle Unitree Dex1-1 (deux moteurs M4010 duaux) sur des sujets DDS pour l'intégration dans des applications robotiques. Fournit les interfaces d'étalonnage, de rétroaction d'état et de commande correspondant à l'écosystème Unitree SDK2.
**Comment ça marche :** Un service de passerelle série-vers-DDS écrit en C++ qui communique avec deux moteurs M4010 (IDs moteur 0 et 1, commandant les doigts droit et gauche) via libserialport sur port série. Publie l'état de la pince et accepte les commandes de mouvement via les sujets CycloneDDS (rt/dex1/right/cmd, rt/dex1/left/cmd, etc.). Inclut un utilitaire d'étalonnage et une configuration de démarrage automatique systemd. Supporte à la fois arm64 (NVIDIA Jetson Orin NX) et amd64 (x86_64) avec paquets de dépendance libserialport précompilés.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) est le développeur de la pince Dex1-1 et du moteur M4010 qu'elle actionne. Ce service intègre la pince dans unitree_sdk2, qui utilise CycloneDDS pour la communication de contrôle des robots.
**Équivalent occidental :** Pilote d'interface matérielle ROS2 (Open Robotics), Interface de pince Universal Robots (Universal Robots)
**Maturité :** Actif (★ 25, 9 forks, mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/dex1_1_service
---
