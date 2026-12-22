---
## unitreerobotics/unitree_ros
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 70/100
**Problème résolu :** Fournit des environnements de simulation ROS et des interfaces de contrôle articulaire bas niveau (couple, position, vitesse) pour les quadrupèdes, humanoïdes, bras et mains dextères Unitree dans Gazebo, permettant le développement de contrôleurs au niveau articulaire sans accès au matériel physique.
**Comment ça marche :** Le dépôt contient des descriptions de robots URDF/SDF organisées par morphologie (quadrupèdes, humanoïdes, bras, mains) et des fichiers de lancement pour instancier les modèles dans Gazebo avec des contrôleurs articulaires. C'est une pure collection de paquets ROS écrite en XML et Python, sans exigences de compilation ou d'inférence externe. Elle s'intègre aux interfaces articulaires standard de Gazebo pour les commandes de couple/position/vitesse. Le paquet ne fournit que le contrôle bas niveau ; pour la locomotion haut niveau (démarches de marche), les utilisateurs doivent compiler par rapport à unitree_sdk2 (basé sur DDS pour Go2/B2/H1/G1) ou unitree_legged_sdk (basé sur UDP pour les anciens robots comme Go1/A1/B1) afin de contrôler le matériel réel.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des robots quadrupèdes (Go1, Go2, A1, B1, B2), humanoïdes (H1, G1), le bras robotique Z1 et les mains dextères. Ce dépôt fournit des modèles de simulation et l'intégration Gazebo pour l'ensemble de la gamme de produits Unitree, permettant aux développeurs nationaux et internationaux de prototyper des algorithmes de contrôle.
**Équivalent occidental :** Cadre ROS2 control, simulateur de robots Webots, Isaac Sim (NVIDIA)
**Maturité :** Stable (★ 1678, 470 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_ros
---
