---
## unitreerobotics/unilidar_sdk2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir une interface unifiée pour acquérir des données de nuage de points et d'IMU à partir du LiDAR Unitree L2, et pour configurer son mode de travail (champ de vision standard ou grand angle, mesure 3D ou 2D, IMU activée ou non, liaison Ethernet ou série). Le SDK est une bibliothèque C++ accompagnée de paquets d'intégration ROS1 et ROS2.
**Comment ça marche :** Le SDK est divisé en trois couches : (1) unitree_lidar_sdk, une bibliothèque C++ qui gère la communication UDP (Ethernet) ou série avec le matériel L2 et expose les accesseurs de nuage de points/IMU et les définisseurs de configuration ; (2) unitree_lidar_ros et unitree_lidar_ros2, qui encapsulent la couche C++ dans les éditeurs sensor_msgs de ROS. La compilation utilise CMake. La cible matérielle est le LiDAR Unitree L2 (mesure 3D par défaut, mode 2D disponible).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des robots à pattes et leurs propres capteurs LiDAR ; ce SDK est le pilote officiel du LiDAR Unitree L2.
**Équivalent occidental :** ouster-sdk (Ouster), sick_scan_xd (SICK)
**Maturité :** Expérimental (★ 112, 65 forks, mis à jour 2025-03)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unilidar_sdk2
---
