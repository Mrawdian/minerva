---
## unitreerobotics/unitree_ros2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Exposer les robots quadrupèdes et humanoïdes Unitree (Go2, B2, H1) aux développeurs ROS2 en encapsulant le SDK propriétaire Unitree SDK2 (qui utilise CycloneDDS) dans des types de messages ROS2, éliminant le besoin d'apprendre le SDK du fournisseur.
**Comment ça marche :** Le référentiel fournit des paquets ROS2 qui s'ajoutent à Unitree SDK2 et CycloneDDS. Il inclut des définitions de messages pour les robots Go2, B2 et H1 dans cyclonedds_ws/unitree/unitree_go et cyclonedds_ws/unitree/unitree_api, ainsi que des applications d'exemple dans un espace de travail séparé. Le code est construit avec colcon (système de compilation ROS2) et testé sur Ubuntu 20.04 (ROS2 Foxy) et Ubuntu 22.04 (ROS2 Humble) ; la compilation nécessite libyaml-cpp-dev, rmw-cyclonedds-cpp et rosidl-generator-dds-idl. Les développeurs peuvent également utiliser Docker ou VS Code Dev Containers pour l'environnement de développement.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les quadrupèdes Go2 et B2 et l'humanoïde H1, qui utilisent tous la communication basée sur CycloneDDS dans Unitree SDK2 ; cet adaptateur ROS2 connecte ces robots à l'écosystème des intergiciels ROS2.
**Équivalent occidental :** Boston Dynamics Spot SDK, intégration ANYmal ROS2, pilotes ROS Clearpath Warthog/Husky
**Maturité :** Stable (★ 915, 268 forks, mis à jour 2026-07)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_ros2
---
