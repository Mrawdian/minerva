---
## unitreerobotics/unitree_sdk2_python
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournit des liaisons Python pour le SDK2 Unitree, permettant le contrôle de robot haut et bas niveau (locomotion, commandes de couple articulaire, lecture de capteur) et l'entrée de contrôleur sans fil via DDS (CycloneDDS) pour les quadrupèdes et humanoïdes Unitree.
**Comment ça marche :** Enveloppe Python 3.8+ autour d'unitree_sdk2 utilisant CycloneDDS 0.10.2 pour la communication inter-processus. L'API haut niveau abstrait les modes sport (arrêt, contrôle de vitesse, suivi de trajectoire) ; l'API bas niveau expose le contrôle moteur direct (consignes d'angle/couple articulaire avec gains Kp/Kd) et la télémétrie IMU/état. Les exemples démontrent la messagerie pub/sub, le sondage d'état et la gestion d'entrée manette ; les utilisateurs configurent le nom d'interface réseau (Ethernet) en tant qu'argument CLI.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des quadrupèdes (Go2, B2, A1, Go1, B1) et des humanoïdes (H1, G1) fonctionnant sur unitree_sdk2 ; ce dépôt est l'interface Python officielle pour contrôler ces robots via Ethernet DDS.
**Équivalent occidental :** ROS 2 (Open Robotics), bibliothèques robot_control, Spot SDK (Boston Dynamics)
**Maturité :** Stable (★ 869, 357 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_python
---
