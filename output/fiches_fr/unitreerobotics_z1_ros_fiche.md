---
## unitreerobotics/z1_ros
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 57/100
**Problème résolu :** Fournit un pilote ROS et une interface matérielle pour le bras robotisé Unitree Z1, permettant l'intégration avec MoveIt pour la planification des mouvements et la commande via la communication UDP.
**Comment ça marche :** Le paquet comprend sept paquets ROS : z1_bingup pour le démarrage, z1_controller pour la commande du bras et la connexion SDK, z1_hw comme interface matérielle MoveIt (crée joint_trajectory_controller et un serveur d'action pour le préhenseur), z1_moveit_config pour la configuration MoveIt, z1_rviz pour la visualisation, z1_examples pour des exemples d'utilisation de MoveIt, et z1_sdk pour des exemples de communication basée sur UDP. Écrit en C++ et Python pour ROS (version non spécifiée dans l'extrait). Communique avec le bras Z1 via UDP ; non compatible avec les dépôts séparés unitreerobotics/z1_sdk ou z1_controller.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique le bras robotisé Z1 et d'autres robots quadrupèdes et humanoïdes ; ce paquet ROS est le pilote officiel pour l'intégration de Z1 avec l'écosystème ROS open-source.
**Équivalent occidental :** Pilote ROS Universal Robots (Universal Robots), interface ROS Franka Emika Panda
**Maturité :** Expérimental (★ 44, 31 forks, mis à jour 2024-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/z1_ros
---
