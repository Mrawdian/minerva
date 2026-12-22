---
## unitreerobotics/unitree_sdk2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir un SDK C++ unifié pour les robots quadrupèdes et humanoïdes Unitree (Go2, B2, H1, G1) pour gérer la communication basée sur DDS, les requêtes d'état, le contrôle moteur et la transmission de données de capteurs sans exposer les détails des protocoles bas niveau.
**Comment ça marche :** Le SDK est une bibliothèque C++ construite sur CMake (3.10+) avec des dépendances sur libyaml-cpp, Eigen3, Boost et libfmt. Il supporte aarch64 et x86_64 Linux (Ubuntu 20.04 LTS). La communication utilise CycloneDDS pour la messagerie temps réel entre le contrôleur hôte et le robot. Les applications se lient au SDK via la fonction find_package() de CMake et invoquent les API de contrôle/capteurs ; des exemples démontrent les commandes de mouvement et la surveillance d'état.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les robots quadrupèdes Go2, B2 et humanoïdes H1, G1 que ce SDK contrôle. La bibliothèque abstrait la couche de communication propriétaire basée sur DDS d'Unitree.
**Équivalent occidental :** ROS 2 (Open Robotics), Spot SDK (Boston Dynamics), bibliothèques de contrôle moteur Clearpath Robotics (Clearpath Robotics)
**Maturité :** Stable (★ 1501, 409 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2
---
