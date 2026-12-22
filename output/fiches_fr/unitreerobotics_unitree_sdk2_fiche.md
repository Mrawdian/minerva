---
## unitreerobotics/unitree_sdk2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir un SDK C++ unifié pour les robots quadrupèdes et humanoïdes de la génération actuelle d'Unitree (Go2, B2, H1, G1) utilisant une communication basée sur DDS, en abstrayant le contrôle matériel et les requêtes d'état dans une bibliothèque réutilisable.
**Comment ça marche :** unitree_sdk2 est une bibliothèque C++ construite avec CMake qui encapsule la messagerie DDS (CycloneDDS) pour la communication robotique. Elle cible Ubuntu 20.04 sur les processeurs aarch64 et x86_64 ; les exemples montrent l'intégration via le find_package() CMake standard. Les dépendances incluent libyaml-cpp pour la configuration, Eigen pour l'algèbre linéaire, et Boost. La bibliothèque remplace l'ancienne unitree_legged_sdk basée sur UDP utilisée par Go1/A1/B1.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des robots quadrupèdes (Go2, B2) et des humanoïdes (H1, G1), ainsi que des bras robotiques (Z1) et des actionneurs et LiDARs propriétaires ; ce SDK contrôle leurs plateformes de génération actuelle.
**Équivalent occidental :** ROS 2 (Open Robotics), Spot SDK (Boston Dynamics), Isaac SDK
**Maturité :** Stable (★ 1501, 409 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2
---
