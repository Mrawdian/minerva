---
## unitreerobotics/unitree_ros [MODIFIÉ]
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 70/100
**Problème résolu :** Fournit des paquets de simulation ROS et des modèles URDF pour robots quadrupèdes, humanoïdes et manipulateurs Unitree dans Gazebo, permettant un contrôle articulaire de bas niveau (couple, position, vitesse angulaire) pour plus de 25 variantes de robots pendant le développement avant le déploiement sur du matériel physique.
**Comment ça marche :** Le dépôt contient des descriptions URDF et des fichiers de lancement pour chaque modèle de robot Unitree organisés sous robots/. Il s'intègre avec le simulateur Gazebo via ROS pour le contrôle au niveau des articulations, supportant les quadrupèdes (A1, Go1, Go2, B1, B2, As2, AlienGo, Laikago), les humanoïdes (H1, G1, R1, H2), les manipulateurs mobiles et les mains dextres avec des nombres de DDL variables (12 à 61). Le contrôle du robot réel utilise le paquet unitree_ros_to_real associé et les kits SDK matériel correspondants (unitree_sdk2 sur DDS pour les robots plus récents, unitree_legged_sdk sur UDP pour les plus anciens). Écrit en C++ et Python dans les écosystèmes ROS 1 et ROS 2.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des robots quadrupèdes (Go1, Go2, A1, B1, B2), des robots humanoïdes (H1, G1), le bras robotique Z1 et des actionneurs propriétaires ; ce dépôt fournit des interfaces de simulation et ROS pour l'ensemble de la gamme de produits Unitree.
**Équivalent occidental :** Isaac Sim avec fichiers de description de robots (NVIDIA), CoppeliaSim, Webots
**Maturité :** Stable (★ 1680, 472 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_ros
---
