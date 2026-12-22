---
## unitreerobotics/D2-Arm
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 62/100
**Problème résolu :** Fournir une interface de contrôle unifiée (SDK Python, conteneur Docker upper-machine, modèle URDF ROS) pour le bras robotique Unitree D2, supportant à la fois la connectivité réseau UDP et série USB avec primitives de mouvement, souscription d'état, contrôle de pince et mise à niveau du micrologiciel.
**Comment ça marche :** Le dépôt fournit quatre composants : (1) logiciel upper-machine ArmEcho en tant qu'images Docker spécifiques à l'architecture (x86_64, aarch64) servies via HTTP sur le port 8000 pour la configuration du bras et la télémétrie ; (2) SDK Python en tant que roues `cp310-abi3` pour CPython 3.10–3.12 sur manylinux2014 (x86_64 et aarch64), exposant un gestionnaire de contexte `connect()` et des méthodes de mouvement (`movej`, `movejp`, `servoj`) via UDP (192.168.123.2:2000 par défaut) ou série USB ; (3) paquet catkin ROS `D2_URDF` avec URDF, maillages et configurations de lancement ; (4) documentation API et 13 scripts d'exemple couvrant le mouvement, la pince, la mise à niveau du micrologiciel, l'apprentissage et la lecture, et le contrôle MIT expert. Un seul client peut contrôler le bras à la fois.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des bras robotiques, des quadrupèdes, des humanoïdes et des actionneurs ; le D2 est leur produit de bras robotique collaboratif. Le paquet de livraison cible Ubuntu 22.04 (x86_64/ARM64) en tant que hôte upper-machine.
**Équivalent occidental :** ROS MoveIt (Open Robotics), SDK URScript de Universal Robots (Universal Robots), ROBOGUIDE FANUC / SDK Contrôleur CRX (FANUC)
**Maturité :** Actif (★ 1, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/D2-Arm
---
