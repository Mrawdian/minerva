---
## unitreerobotics/unitree_ros2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Activer la communication native ROS2 avec les robots quadrupèdes et humanoïdes Unitree (Go2, B2, H1) en tirant parti de la compatibilité du middleware CycloneDDS, éliminant le besoin d'encapsuler les interfaces Unitree SDK2 de bas niveau pour chaque application ROS2.
**Comment ça marche :** Le dépôt fournit les définitions de messages ROS2 et les applications d'exemple qui communiquent directement avec les robots Unitree via CycloneDDS, le même middleware DDS utilisé par ROS2. Il comprend deux espaces de travail : cyclonedds_ws (contenant les paquets ROS2 unitree_go et unitree_api avec définitions de messages) et example (contenant des exemples de contrôle). Supporté sur Ubuntu 20.04 (ROS2 Foxy) et Ubuntu 22.04 (ROS2 Humble) ; nécessite CycloneDDS 0.10.2, rmw-cyclonedds-cpp et libyaml-cpp-dev. Les robots eux-mêmes fonctionnent sur la pile propriétaire Unitree mais exposent une interface DDS.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les robots Go2, B2 et H1, qui communiquent tous nativement via CycloneDDS et sont programmés via Unitree SDK2. Ce wrapper ROS2 cible directement la plateforme et le matériel robotique d'Unitree sans couches de traduction intermédiaires.
**Équivalent occidental :** Pilote Boston Dynamics Spot ROS2 (Boston Dynamics), pile Clearpath Ridgeback ROS2 (Clearpath), intégration ANYmal ROS2 (ANYbotics)
**Maturité :** Stable (★ 915, 268 forks, mis à jour 2026-07)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_ros2
---
