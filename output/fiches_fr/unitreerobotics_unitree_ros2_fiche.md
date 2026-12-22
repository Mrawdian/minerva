---
## unitreerobotics/unitree_ros2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Permettre aux développeurs ROS2 de communiquer directement avec les robots quadrupèdes et humanoïdes Unitree (Go2, B2, H1) en utilisant des messages ROS2 natifs sur CycloneDDS, sans encapsuler l'interface propriétaire du SDK2 Unitree.
**Comment ça marche :** Le dépôt encapsule le SDK2 Unitree (qui utilise CycloneDDS pour la communication du robot) en tant que paquet middleware ROS2. Il fournit des définitions de messages ROS2 pour les robots Unitree dans les espaces de travail (cyclonedds_ws/unitree/unitree_go, unitree_api), supporte les distributions ROS2 foxy et humble sur Ubuntu 20.04 et 22.04, et nécessite la compilation de CycloneDDS 0.10.2 et la construction basée sur colcon. Le code est en C++ et Python ; le dépôt inclut des conteneurs de développement Docker et des workflows CI/CD GitHub Actions.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go2, B2) et des humanoïdes (H1) qui communiquent nativement via CycloneDDS et le SDK2 Unitree ; cet adaptateur ROS2 permet l'intégration directe avec ces robots sans traduction middleware.
**Équivalent occidental :** Boston Dynamics Spot SDK (Boston Dynamics), Clearpath Ridgeback ROS driver (Clearpath Robotics), ANYmal ROS2 integration (ANYbotics)
**Maturité :** Stable (★ 915, 268 forks, mis à jour 2026-07)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_ros2
---
