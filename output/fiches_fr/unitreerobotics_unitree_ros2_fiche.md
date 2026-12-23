---
## unitreerobotics/unitree_ros2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Permettre aux développeurs ROS 2 de contrôler les robots quadrupèdes (Go2, B2) et humanoïdes (H1) de Unitree en utilisant les messages ROS 2 standard et l'intergiciel DDS, sans encapsuler le SDK propriétaire.
**Comment ça marche :** Le référentiel fournit des paquets de messages ROS 2 (unitree_go, unitree_hg, unitree_api) qui correspondent directement au protocole CycloneDDS de Unitree. Les robots Unitree communiquent nativement via CycloneDDS, et puisque ROS 2 utilise DDS comme intergiciel sous-jacent, le robot accepte les messages de sujet ROS 2 sans traduction intermédiaire. Le code est écrit en C++ et nécessite CycloneDDS 0.10.2 (ou plus récent pour ROS 2 Humble), libyaml-cpp et les outils de compilation ROS 2 standard (colcon). Testé sur Ubuntu 20.04 (ROS 2 Foxy) et Ubuntu 22.04 (ROS 2 Humble).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des robots quadrupèdes (Go2, B2) et humanoïdes (H1) dont le micrologiciel implémente nativement la communication CycloneDDS, permettant l'interopérabilité directe avec ROS 2.
**Équivalent occidental :** spot_ros2
**Maturité :** Stable (★ 915, 268 forks, mis à jour 2026-07)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_ros2
---
