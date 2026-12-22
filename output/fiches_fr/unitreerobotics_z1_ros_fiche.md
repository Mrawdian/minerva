---
## unitreerobotics/z1_ros
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 57/100
**Problème résolu :** Fournit une pile de pilotes ROS 1 pour le bras manipulateur Unitree Z1, permettant l'intégration avec MoveIt pour la planification des mouvements et le contrôle via la communication UDP avec le SDK du robot.
**Comment ça marche :** La collection de paquets comprend sept paquets ROS : z1_bingup pour le démarrage, z1_controller pour le contrôle du bras et la communication SDK (basée sur UDP), z1_hw comme interface matérielle MoveIt, z1_moveit_config pour la configuration MoveIt, z1_rviz pour la visualisation, z1_examples pour des exemples d'utilisation de MoveIt, et z1_sdk pour des exemples de communication UDP. Écrit en C++ et Python, il dépend de ROS, MoveIt et du SDK Unitree Z1. Le matériel cible est le bras Unitree Z1.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique le bras manipulateur Z1 et conçoit le protocole de communication ; ce pilote permet aux utilisateurs de ROS de contrôler le matériel de bras propriétaire d'Unitree via son SDK basé sur UDP.
**Équivalent occidental :** MoveIt 2 avec interfaces matérielles personnalisées pour les bras manipulateurs universels (PickNik Robotics), Franka Control Interface pour le bras Panda (Franka Emika)
**Maturité :** Expérimental (★ 44, 31 forks, mis à jour 2024-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/z1_ros
---
