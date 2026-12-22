---
## unitreerobotics/z1_ros
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 57/100
**Problème résolu :** Fournit un pilote ROS et une couche d'abstraction matérielle pour le bras robotique Unitree Z1, permettant la commande via la planification de mouvement MoveIt et l'actionnement du préhenseur par communication UDP avec le micrologiciel du robot.
**Comment ça marche :** La pile de paquets comprend : z1_controller (connexion au SDK Z1 sur UDP), z1_hw (interface matérielle MoveIt exposant joint_trajectory_controller et serveur d'action du préhenseur), z1_moveit_config (configuration MoveIt et cinématique), z1_rviz (visualisation), et z1_examples (exemples d'utilisation). Écrit en C++ (nœuds ROS) et Python. Nécessite ROS (version non spécifiée), MoveIt et le SDK Z1 d'Unitree ; communique avec le robot via UDP vers un bras de fabrication Unitree.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique le bras Z1 et ses actionneurs ; ce pilote permet l'intégration de ce bras dans l'écosystème ROS en encapsulant le protocole de commande UDP propriétaire d'Unitree.
**Équivalent occidental :** MoveIt (Picknik Robotics / communauté ROS), écosystème URCap de Universal Robots (Universal Robots), abb-ros (ABB)
**Maturité :** Expérimental (★ 44, 31 forks, mis à jour 2024-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/z1_ros
---
