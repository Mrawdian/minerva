---
## unitreerobotics/unilidar_sdk2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir un SDK C++ unifié et des packages d'intégration ROS/ROS2 pour acquérir des données de nuages de points et d'IMU à partir du LiDAR Unitree L2, incluant l'accès aux paramètres de configuration via les interfaces UDP et série.
**Comment ça marche :** Le SDK comprend trois couches principales : une bibliothèque C++ de base (unitree_lidar_sdk) communiquant avec le LiDAR via UDP ou port série pour récupérer les mesures brutes de nuage de points et d'IMU ; un package ROS1 (unitree_lidar_ros) qui enveloppe le SDK et publie les topics PointCloud2 et IMU ; et un package ROS2 (unitree_lidar_ros2) avec une fonctionnalité équivalente pour les environnements ROS2. Le LiDAR signale un champ de vue de 192°, commutable à 180°, avec des modes de fonctionnement configurables via des paramètres de contrôle mappés en bits. Aucune architecture de processeur spécifique n'est divulguée ; la communication est agnostique au protocole (abstraction UDP/série).
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique le LiDAR L2 en tant que module capteur pour ses propres quadrupèdes (Go2, B2) et humanoïdes (H1, G1). Le SDK est fourni en open-source aux côtés des autres middleware robotiques d'Unitree, permettant l'intégration dans les piles robots Unitree qui utilisent unitree_sdk2 (basé sur DDS) ou l'ancien unitree_legged_sdk (basé sur UDP).
**Équivalent occidental :** Pilotes de capteurs ROS et SDKs LiDAR de fournisseurs (par exemple, pilotes ROS Velodyne Lidar (Velodyne), packages ROS SICK LiDAR (SICK), SDK Ouster (Ouster)), ros_core (Open Robotics)
**Maturité :** Expérimental (★ 112, 65 forks, mis à jour 2025-03)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unilidar_sdk2
---
