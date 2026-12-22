---
## unitreerobotics/unilidar_sdk2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Acquérir un nuage de points et des données IMU du LiDAR Unitree L2, configurer ses paramètres et publier les flux de capteurs dans les environnements ROS/ROS2. Fournit une interface unifiée sur le code natif C++, ROS 1 et les middleware ROS 2.
**Comment ça marche :** SDK à trois niveaux : une bibliothèque C++ centrale (unitree_lidar_sdk) communique avec le LiDAR L2 via UDP ou port série pour récupérer le nuage de points brut (avec azimut par point, élévation, distance, intensité) et les mesures IMU 6-DOF ; les packages wrapper ROS 1 et ROS 2 (unitree_lidar_ros et unitree_lidar_ros2) analysent les données et publient en tant que topics standard sensor_msgs/PointCloud2 et sensor_msgs/Imu. Le LiDAR supporte la configuration à l'exécution du FOV (standard 180° ou grand angle 192°), de la vitesse de rotation et d'autres paramètres via contrôle par champ de bits.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique le LiDAR L2 dans le cadre de son écosystème de plateforme robotique, qui comprend des quadrupèdes (Go2, B2) et des humanoides (H1, G1) qui intègrent les données de capteurs via le framework unitree_sdk2 basé sur DDS.
**Équivalent occidental :** Pilotes de capteurs ROS (Open Robotics), pilote ROS Velodyne (Velodyne Lidar), pilote ROS2 Ouster (Ouster)
**Maturité :** Expérimental (★ 112, 65 forks, mis à jour 2025-03)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unilidar_sdk2
---
