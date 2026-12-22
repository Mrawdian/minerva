---
## unitreerobotics/dex1_1_service
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 57/100
**Problème résolu :** Fournit un pont série-DDS pour la pince parallèle Unitree Dex1-1 (configuration double moteur M4010), permettant la commande ROS 2 via des sujets DDS standardisés (rt/dex1/right/cmd, rt/dex1/left/cmd) avec étalonnage du moteur et démarrage automatique du système.
**Comment ça marche :** Écrit en C++ avec libserialport pour la communication série vers les moteurs M4010 ; expose l'état/commande de la pince via le middleware DDS ; inclut l'utilitaire d'étalonnage (dex1_1_gripper_server) pour le mappage des identifiants de moteur et la configuration du point zéro ; cible les architectures arm64 (NVIDIA Jetson Orin NX) et amd64 ; regroupe les paquets .deb hors ligne libserialport0/libserialport-dev (v0.1.1) pour Ubuntu 22.04 afin d'éviter les problèmes de résolution des dépendances.
**Spécificité chinoise :** Développé par Unitree Robotics, un fabricant chinois de robotique quadrupède/pince ; le Dex1-1 est une gamme de pinces parallèles conçue par Unitree. Aucune intégration détectée avec les plateformes nuagiques chinoises (Baidu, Ali, Tencent) ou les normes chinoises propriétaires.
**Équivalent occidental :** Contrôleurs de pince MoveIt 2, paquets ROS de pince Universal Robots
**Maturité :** Actif (★ 25, 9 forks, mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/dex1_1_service
---
