---
## unitreerobotics/dex1_1_service
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 57/100
**Problème résolu :** Fournit un service de passerelle série-DDS pour la pince parallèle deux doigts Unitree Dex1-1, permettant le contrôle et la rétroaction d'état des moteurs M4010 duels sur le middleware ROS 2. Abstrait la communication moteur bas niveau en sujets DDS pour la téléopération multi-bras ou les systèmes de préhension autonomes.
**Comment ça marche :** Un service C++ qui s'exécute sur Ubuntu 22.04 (arm64 sur NVIDIA Jetson Orin NX, amd64 sur PC x86_64) et fait le pont entre la communication série et les moteurs M4010 de la pince Dex1-1 vers ROS 2 DDS. Chaque doigt de la pince (gauche/droite, ID moteur 0/1) expose des sujets de commande et d'état (rt/dex1/right/cmd, rt/dex1/right/state, etc.). Les dépendances incluent libserialport (pour l'E/S série) et CycloneDDS (middleware standard d'Unitree). Le service comprend des routines d'étalonnage et l'intégration autostart systemd.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe la pince Dex1-1 et l'actionneur M4010 ; ce service intègre la pince dans l'écosystème ROS 2 standard d'Unitree en utilisant CycloneDDS, cohérent avec leurs SDK de robots quadrupèdes et humanoïdes (unitree_sdk2).
**Équivalent occidental :** MoveIt (PickNik Robotics), Universal Robots+ (URPlus), NVIDIA Isaac SDK (NVIDIA)
**Maturité :** Actif (★ 25, 9 forks, mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/dex1_1_service
---
