---
## unitreerobotics/dex1_1_service
**Type :** Driver
**Domaine :** Robotique
**Score de pertinence :** 57/100
**Problème résolu :** Expose la communication série de commandes/états avec le préhenseur à mâchoires parallèles Dex1-1 d'Unitree (moteurs doubles M4010) via le middleware DDS, permettant l'intégration dans des applications de robotique qui utilisent l'architecture SDK2 d'Unitree.
**Comment ça marche :** Un daemon passerelle C++ série-vers-DDS (dex1_1_gripper_server) qui se connecte à deux contrôleurs de moteurs M4010 (ID moteurs 0 et 1 pour les préhenseurs droit et gauche) via libserialport et publie/s'abonne aux topics CycloneDDS (rt/dex1/right/cmd, rt/dex1/right/state, rt/dex1/left/cmd, rt/dex1/left/state). Comprend des outils d'étalonnage et une configuration de démarrage automatique systemd. Les paquets pré-compilés libserialport0 et libserialport-dev sont fournis pour arm64 (NVIDIA Jetson Orin NX) et amd64 (x86_64).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit le préhenseur Dex1-1 et l'actionneur M4010 ; ce service intègre le préhenseur dans l'écosystème SDK2 basé sur DDS d'Unitree utilisé par leurs plateformes robotiques Go2, B2, H1 et G1.
**Équivalent occidental :** Robotiq ROS driver, Universal Robots ROS driver (Universal Robots), Schunk gripper driver stack
**Maturité :** Actif (★ 25, 9 forks, mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/dex1_1_service
---
