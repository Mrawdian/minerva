---
## unitreerobotics/point_lio_unilidar
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Adapter l'algorithme d'odomètrie lidar-inertielle Point-LIO pour fonctionner avec les capteurs LiDAR L1 et L2 d'Unitree pour les robots mobiles à basse vitesse. Fournit l'intégration ROS et des exemples de lancement pour SLAM/cartographie avec le matériel Unitree.
**Comment ça marche :** Implémentation C++ de Point-LIO encapsulée en nœuds ROS ; dépend de Point-LIO (de HKU-MARS), Eigen, PCL et soit unilidar_sdk (pour L1) soit unilidar_sdk2 (pour L2). S'exécute sur Ubuntu 20.04 avec ROS Noetic. Accepte les nuages de points LiDAR et les données IMU, produit l'odomètrie et les cartes de nuages de points ; inclut la capacité de lecture de rosbag pour les tests basés sur des ensembles de données.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) développe et vend les LiDARs L1 et L2 ciblés par cette implémentation ; le projet intègre étroitement les SDK lidar officiels d'Unitree et est conçu pour les robots mobiles à basse vitesse d'Unitree.
**Équivalent occidental :** ROS2 Nav Stack avec Cartographer (Google), Autoware Perception (Tier IV), middleware Clearpath Robotics (Clearpath)
**Maturité :** Expérimental (★ 543, 101 forks, mis à jour 2025-06)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/point_lio_unilidar
---
