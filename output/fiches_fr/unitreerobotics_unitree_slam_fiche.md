---
## unitreerobotics/unitree_slam
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 53/100
**Problème résolu :** Fournit une interface C++ et un code d'exemple pour intégrer la fonctionnalité SLAM (Simultaneous Localization and Mapping) avec les robots Unitree (humanoid H1 présenté en démo). Abstrait la communication via le protocole réseau d'Unitree pour activer l'estimation de pose en temps réel et la cartographie sur la plateforme robotique.
**Comment ça marche :** Le dépôt contient un système de compilation basé sur CMake ciblant les robots Unitree, établissant des liens avec les bibliothèques précompilées dans `unitree_robotics/lib/` organisées par architecture CPU (x86_64, ARM, etc.). La démo (`demo_h1`) communique via Ethernet (paramètre : nom de l'interface réseau) pour interroger l'état du robot. Aucun moteur d'inférence ni fichier de modèle n'est inclus ; le calcul SLAM s'effectue soit sur le robot, soit sur un nœud de calcul connecté. Écrit en C++ et repose sur les binaires SDK propriétaires d'Unitree pour la communication avec le robot.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes et humanoides (Go2, B2, H1, G1). Ce dépôt fournit l'interface d'intégration SLAM pour la flotte de robots d'Unitree, complétant le SDK unifié (unitree_sdk2 pour les robots plus récents via DDS) utilisé pour commander et interroger l'état du robot.
**Équivalent occidental :** Boston Dynamics SDK (Boston Dynamics), Open Robotics ROS 2 nav2 SLAM stack (Open Robotics)
**Maturité :** Actif (★ 2, 3 forks, mis à jour 2026-07)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_slam
---
