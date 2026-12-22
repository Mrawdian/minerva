---
## unitreerobotics/unitree_mujoco
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Permettre aux développeurs de tester et vérifier les programmes de contrôle des robots Unitree en simulation MuJoCo avant le déploiement sur du matériel physique, en établissant un pont entre unitree_sdk2 / unitree_sdk2_python et MuJoCo via une interface de messages basée sur DDS.
**Comment ça marche :** Le simulateur encapsule la physique MuJoCo avec les modèles MJCF des robots Unitree et traduit les messages DDS unitree_sdk2 (LowCmd, LowState, SportModeState, IMUState) en actuation MuJoCo et retour d'état. Deux implémentations fournies : C++ (utilisant unitree_sdk2 et MuJoCo 3.3.6 comme dépendances directes) et Python (utilisant unitree_sdk2_python). Supporte Go2, B2, H1, B2w, Go2w (IDL unitree_go) et G1, H1-2, AS2 (IDL unitree_hg) ; aucune restriction d'architecture CPU spécifique au-delà de Linux/x86-64 pour l'hôte simulateur.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) développe des quadrupèdes (Go2, B2) et des humanoïdes (H1, G1) qui utilisent un contrôle moteur propriétaire basé sur DDS ; ce simulateur permet aux développeurs travaillant avec unitree_sdk2 de rester dans l'écosystème Unitree pendant le cycle de validation sim-to-real.
**Équivalent occidental :** Isaac Sim (NVIDIA), CoppeliaSim, Gazebo (Open Robotics)
**Maturité :** Stable (★ 1352, 450 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_mujoco
---
