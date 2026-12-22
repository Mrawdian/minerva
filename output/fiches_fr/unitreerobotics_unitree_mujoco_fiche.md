---
## unitreerobotics/unitree_mujoco
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Fournit un simulateur basé sur MuJoCo qui accepte les programmes de contrôle Unitree SDK2 (messages LowCmd, LowState, SportModeState, IMUState) sans modification, permettant la validation des contrôleurs moteurs et des observateurs d'état avant le déploiement sur des robots Unitree physiques.
**Comment ça marche :** Le simulateur relie Unitree SDK2 (un cadre de contrôle basé sur DDS pour les robots Unitree) au moteur de physique MuJoCo. Il comprend des implémentations C++ et Python ; la version C++ (recommandée) utilise unitree_sdk2 et mujoco (liés depuis ~/.mujoco), tandis que la version Python utilise unitree_sdk2_python. Les robots (Go2, B2, H1, G1, AS2) sont décrits au format MJCF ; les commandes moteur sont envoyées via les messages LowCmd et l'état est retourné sous forme de LowState/SportModeState/IMUState. Actuellement limité au contrôle moteur bas niveau, avec deux schémas IDL de messages : unitree_go (Go2, B2, H1, B2w, Go2w) et unitree_hg (G1, H1-2, AS2).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go2, B2) et des humanoides (H1, G1) qui communiquent via son propre cadre unitree_sdk2 basé sur DDS ; ce simulateur est l'outil officiel pour valider les contrôleurs par rapport aux modèles de robots Unitree avant les tests physiques.
**Équivalent occidental :** Gazebo (Open Robotics), CoppeliaSim (Coppelia Robotics), webots (Cyberbotics)
**Maturité :** Stable (★ 1352, 450 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_mujoco
---
