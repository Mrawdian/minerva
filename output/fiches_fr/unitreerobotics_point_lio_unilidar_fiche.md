---
## unitreerobotics/point_lio_unilidar
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Adapter l'algorithme d'odométrie lidar-inertielle Point-LIO pour fonctionner avec les capteurs LiDAR L1 et L2 d'Unitree destinés aux robots mobiles basse vitesse. Fournit l'intégration ROS et des fichiers launch d'exemple pour le SLAM et la cartographie en temps réel.
**Comment ça marche :** Implémentation C++ de Point-LIO encapsulée dans une architecture de nœud ROS. Dépend de Point-LIO (HKU-MARS), Eigen, PCL et ROS Noetic. S'intègre avec unilidar_sdk (pour L1) et unilidar_sdk2 (pour L2) d'Unitree via transmission de messages ROS. L'algorithme fusionne les nuages de points LiDAR et les données IMU pour estimer l'odométrie du robot et construire des cartes d'occupation. Peut fonctionner sur des données de capteurs en direct ou sur des ensembles de données rosbag enregistrés. Génère des cartes de nuages de points (.pcd) visualisables avec pcl_viewer.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique les capteurs LiDAR L1 et L2 et fournit les SDK propriétaires (unilidar_sdk, unilidar_sdk2) avec lesquels ce code s'intègre. Le package est conçu spécifiquement pour les produits LiDAR économiques à balayage non répétitif d'Unitree utilisés sur les quadrupèdes Unitree et autres plates-formes mobiles basse vitesse.
**Équivalent occidental :** Cartographer, LOAM, LeGO-LOAM
**Maturité :** Expérimental (★ 543, 101 forks, mis à jour 2025-06)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/point_lio_unilidar
---
