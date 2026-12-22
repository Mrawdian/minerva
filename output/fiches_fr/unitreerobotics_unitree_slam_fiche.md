---
## unitreerobotics/unitree_slam
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 53/100
**Problème résolu :** Fournit une interface C++ et un code d'exemple pour intégrer la fonctionnalité SLAM (Simultaneous Localization and Mapping) dans les robots humanoïdes et quadrupèdes Unitree via Ethernet. Démontre comment communiquer avec le matériel du robot via l'interface réseau et invoquer le traitement SLAM.
**Comment ça marche :** Le référentiel contient un système de compilation C++ basé sur CMake qui se lie aux bibliothèques robot précompilées d'Unitree (libunitree_robotics.so pour les architectures x86_64 et ARM) et présumément un composant de bibliothèque SLAM. La sortie de compilation est un exécutable de démonstration (demo_h1) qui se connecte à un robot via l'interface Ethernet spécifiée et exécute SLAM. Les dépendances incluent le groupe de bibliothèques unitree_robotics ; l'implémentation exacte de l'algorithme SLAM n'est pas détaillée dans l'extrait README.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go1, Go2, A1, B1, B2) et des humanoïdes (H1, G1) avec des piles de perception et de contrôle intégrées. Cet exemple étend la capacité de l'humanoïde H1 en enveloppant SLAM comme une interface accessible via Ethernet alignée avec les modèles de communication robot standard d'Unitree.
**Équivalent occidental :** Pile de navigation ROS 2 Navigation2 (Open Robotics), Isaac SDK, SDK Clearpath Robotics Boxer
**Maturité :** Actif (★ 2, 3 forks, mis à jour 2026-07)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_slam
---
