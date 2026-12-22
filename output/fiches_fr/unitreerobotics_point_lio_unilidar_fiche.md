---
## unitreerobotics/point_lio_unilidar
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Adapter l'algorithme d'odométrie LiDAR-inertielle Point-LIO aux capteurs LiDAR L1 et L2 d'Unitree pour l'estimation de trajectoire et la cartographie dans les robots mobiles à basse vitesse en conditions de vibration et de mouvement agressif.
**Comment ça marche :** Package C++ ROS encapsulant l'algorithme Point-LIO pour les LiDAR Unitree L1 et L2 (FoV 360° × 90°, balayage non répétitif). Nécessite Ubuntu 20.04, ROS Noetic, Eigen, PCL et soit unilidar_sdk (L1) soit unilidar_sdk2 (L2). Lancement via roslaunch produisant nuages de points et odométrie ; testé avec rejeu de rosbag et streaming de capteur en direct.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des quadrupèdes (Go2, B2, A1, Go1, B1) et des humanoïdes (H1, G1) équipés de modules LiDAR propriétaires L1 et L2 ; ce référentiel intègre ces capteurs avec l'algorithme Point-LIO pour l'odométrie sur les plates-formes Unitree.
**Équivalent occidental :** Packages de navigation ROS avec moteurs d'odométrie lidar-inertielle (p. ex. variantes LOAM dans l'écosystème ROS, SDK Warthog de Clearpath Robotics (Clearpath Robotics)), bien qu'aucun équivalent direct ne combine un LiDAR d'un fournisseur spécifique avec Point-LIO intégré ROS pour une plate-forme de robot donnée
**Maturité :** Expérimental (★ 543, 101 forks, mis à jour 2025-06)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/point_lio_unilidar
---
