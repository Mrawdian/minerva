---
## unitreerobotics/unitree_ros
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 70/100
**Problème résolu :** Fournit des interfaces de simulation et de contrôle basées sur ROS pour les robots quadrupèdes, humanoïdes, à roues et manipulateurs mobiles Unitree dans Gazebo, permettant le contrôle articulaire bas niveau (couple, position, vitesse angulaire) et l'intégration avec les frameworks de contrôle haut niveau.
**Comment ça marche :** Le dépôt contient des paquets de description de robot URDF/SDF organisés sous robots/ pour chaque plateforme Unitree (Go1, Go2, A1, B1, B2, H1, G1, bras Z1, mains Dex, etc.), l'intégration de simulation Gazebo via les greffons gazebo_ros pour le contrôle articulaire, et des fichiers de lancement pour le déploiement de modèles. Écrit en XML (URDF), Python et CMake ; construit sur ROS (Noetic/Humble), Gazebo et la pile gazebo_ros_control standard. Cible x86 Linux pour la simulation ; le contrôle du robot réel utilise soit unitree_sdk2 (basé sur DDS pour les robots plus récents) soit unitree_legged_sdk (basé sur UDP pour les quadrupèdes plus anciens).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des robots quadrupèdes (Go1, Go2, A1, B1, B2), des humanoïdes (H1, G1), le bras robotique Z1 et des mains dextères ; ce dépôt est la couche de simulation open-source pour leur firmware de robot propriétaire et leur SDK.
**Équivalent occidental :** Isaac Lab (NVIDIA), Webots (Cyberbotics), CoppeliaSim (Coppelia Robotics)
**Maturité :** Stable (★ 1678, 470 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_ros
---
