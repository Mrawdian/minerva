---
## unitreerobotics/unitree_slam
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 53/100
**Problème résolu :** Fournir une interface logicielle pour l'intégration SLAM (Simultaneous Localization and Mapping) sur les robots quadrupèdes et humanoïdes Unitree (H1, Go2, B2). Encapsule la communication perception-contrôle sur la couche de messagerie DDS standard du robot.
**Comment ça marche :** Bibliothèque C++ encapsulant les interfaces de nœud SLAM compatibles avec le unitree_sdk2 d'Unitree, qui utilise CycloneDDS pour la communication inter-processus. Le système de compilation est CMake ; les dépendances binaires sont pré-compilées pour x86_64 et ARM64 (détection via uname -m). La sélection de l'interface réseau (par exemple, eth0) est exposée au démarrage de la démo. Aucun GPU/NPU explicite ou codec vidéo n'est mentionné ; à confirmer si l'odomètrie visuelle ou la fermeture de boucle s'exécutent sur le robot ou hors du robot.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go1, Go2, B1, B2) et humanoïdes (H1, G1). Ce dépôt intègre la perception SLAM dans leur pile SDK robotique actuelle, qui communique via les protocoles DDS et UDP spécifiques aux plates-formes Unitree.
**Équivalent occidental :** ROS 2 Navigation Stack (Open Robotics), LOAM/LIO-SAM (CMU/MIT, référence universitaire), Cartographer (Google)
**Maturité :** Actif (★ 2, 3 forks, mis à jour 2026-07)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_slam
---
