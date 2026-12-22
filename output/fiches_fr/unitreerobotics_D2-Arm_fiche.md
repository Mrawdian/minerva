---
## unitreerobotics/D2-Arm
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 62/100
**Problème résolu :** Fournit le SDK, le logiciel de contrôle et l'intégration ROS pour le bras robotique D2 d'Unitree. Résout spécifiquement l'absence de paquets de livraison ouverts regroupant le SDK Python (avec support UDP et série USB), l'interface de supervision basée Docker (ArmEcho) et les modèles URDF pour la simulation et la planification de mouvement.
**Comment ça marche :** Le paquet comprend quatre composants principaux : (1) ArmEcho — une interface web conteneurisée Docker (disponible sous forme d'archives tar x86_64 et ARM64) avec visualisation du mouvement et configuration système sur HTTP ; (2) SDK Python livré sous forme de roues `cp310-abi3` pour CPython 3.10–3.12 sur manylinux2014 (x86_64 et aarch64), supportant les transports UDP (par défaut : 192.168.123.2:2000) et série USB (pyserial optionnel) ; (3) paquet catkin ROS `D2_URDF` avec URDF, maillages et configurations de lancement ; (4) documentation API et 13 scripts d'exemple Python couvrant l'activation/désactivation, le mouvement articulaire/cartésien, le contrôle de pince, la mise à niveau du micrologiciel, l'apprentissage et la rejeu, et le contrôle brut de style MIT expert. Exclusion mutuelle appliquée au moment de la connexion.
**Spécificité chinoise :** Hébergé sur Gitee/GitHub par unitreerobotics ; aucune spécificité chinoise particulière au-delà de l'auteur.
**Équivalent occidental :** MoveIt (Picknik Robotics / écosystème ROS) pour la planification de mouvement, SDK Python de Franka Emika pour le contrôle du bras robotique, ABB RobotStudio pour la simulation du bras et la programmation hors ligne.
**Maturité :** Actif (★ 1, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/D2-Arm
---
