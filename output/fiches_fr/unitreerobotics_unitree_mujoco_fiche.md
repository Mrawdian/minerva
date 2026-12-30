---
## unitreerobotics/unitree_mujoco
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Fournir un simulateur basé sur MuJoCo qui expose la même interface de messages DDS que les robots Unitree, permettant aux programmes de contrôle écrits avec unitree_sdk2, unitree_sdk2_python ou unitree_ros2 d'être testés en simulation avant de tourner sur le robot réel.
**Comment ça marche :** Le simulateur encapsule MuJoCo (le moteur physique de Google DeepMind) avec une couche middleware DDS qui reproduit les types de messages bas niveau et d'état du robot réel (LowCmd, LowState, SportModeState, IMUState). Seul le contrôle bas niveau est pris en charge, et SportModeState reste lisible dans le simulateur alors qu'il ne l'est plus sur le robot réel une fois le service de mouvement intégré coupé. Deux implémentations sont fournies : C++ (recommandée, utilisant unitree_sdk2 et MuJoCo 3.3.6) et Python (unitree_sdk2_python). Des fichiers de modèles robots MJCF pour Go2, B2, H1, G1 et AS2 sont inclus ; un outil de génération de terrain permet des scénarios de simulation complexes.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go2, B2, H1, G1, AS2) qui communiquent via unitree_sdk2 sur DDS ; ce simulateur cible directement les protocoles de messages et les configurations matérielles de ces robots.
**Équivalent occidental :** Aucun — il s'agit du pont DDS d'Unitree pour MuJoCo (Google DeepMind)
**Maturité :** Stable (★ 1355, 450 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_mujoco
---
