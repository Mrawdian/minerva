---
## unitreerobotics/unitree_ros
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 70/100
**Problème résolu :** Fournit les interfaces de simulation ROS et de contrôle pour robots quadrupèdes, humanoïdes et manipulateurs Unitree dans Gazebo, permettant le contrôle articulaire bas niveau (couple, position, vitesse) sur un portefeuille diversifié de morphologies de robot sans nécessiter l'accès à du matériel réel.
**Comment ça marche :** Le dépôt contient des descriptions de robot URDF/SDF et des fichiers de lancement pour plus de 30 modèles de robots Unitree organisés dans le répertoire `robots/`. Chaque modèle définit la cinématique (les comptages DDL vont de 6 à 75 selon la configuration), les contrôleurs articulaires et les paramètres de simulation Gazebo. Il s'intègre à ROS via les contrôleurs articulaires standard; il est complémentaire à `unitree_ros_to_real` pour contrôler les robots réels via DDS (CycloneDDS sur les unités plus récentes) ou UDP (Go1/A1/B1 plus anciens). Écrit en Python et XML (URDF), il n'a pas de contraintes CPU/RTOS spécifiques car il s'exécute sur tout hôte compatible ROS (généralement Linux sur x86-64 ou ARM).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les plates-formes robotiques (Go1, Go2, A1, B1, B2, H1, G1, Z1, etc.) dont ce dépôt fournit les modèles et interfaces de contrôle; le dépôt est la couche d'intégration ROS officielle pour l'écosystème Unitree.
**Équivalent occidental :** Boston Dynamics SDK, paquets ANYmal ROS (ANYbotics), paquets de simulation HyQ (IIT)
**Maturité :** Stable (★ 1678, 470 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_ros
---
