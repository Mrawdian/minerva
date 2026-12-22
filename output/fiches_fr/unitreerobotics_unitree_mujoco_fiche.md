---
## unitreerobotics/unitree_mujoco
**Type :** Tool
**Domaine :** Edge AI
**Score de pertinence :** 68/100
**Problème résolu :** Permettre le transfert transparent des algorithmes de contrôle de la simulation vers les robots quadrupèdes Unitree physiques (Go2, B2, H1, G1, AS2) en fournissant un simulateur basé sur MuJoCo qui parle nativement le protocole de message de bas niveau du SDK2 d'Unitree (LowCmd, LowState, SportModeState, IMUState), éliminant le portage manuel des contrôleurs.
**Comment ça marche :** Le simulateur relie Unitree SDK2 (C++), unitree_sdk2_python et unitree_ros2 au moteur physique MuJoCo via des descriptions de robots MJCF et l'échange de messages basé sur DDS. Deux implémentations fournies : C++ (compilée par rapport à unitree_sdk2 et MuJoCo 3.3.6+ lié dans ~/.mujoco) et Python (enveloppant unitree_sdk2_python). Support des commandes au niveau moteur (LowCmd), retour d'état (LowState), données de pose/vitesse (SportModeState) et télémétrie IMU. Inclut des utilitaires de génération de terrain et des programmes d'exemple pour la validation.
**Spécificité chinoise :** Hébergé sur GitHub par unitreerobotics (Unitree Robotics, un fabricant leading de robots quadrupèdes chinois) ; pas de lien particulier aux normes open-source chinoises, aux fournisseurs de puces ou aux écosystèmes — le projet est un pont de simulation pour le SDK propriétaire d'Unitree.
**Équivalent occidental :** Simulateur Spot de Boston Dynamics (propriétaire), simulateurs de Ghost Robotics (fermés), intégrations Gazebo de Clearpath Robotics pour quadrupèdes — pas d'équivalent open-source direct combinant MuJoCo avec la fidélité du protocole moteur de bas niveau à une plateforme commerciale.
**Maturité :** Stable (★ 1352, 450 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_mujoco
---
