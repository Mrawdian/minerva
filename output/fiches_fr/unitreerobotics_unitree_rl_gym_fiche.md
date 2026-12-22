---
## unitreerobotics/unitree_rl_gym
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Entraîner des politiques d'apprentissage par renforcement pour des robots bipèdes Unitree (Go2, B2, H1, G1) en simulation à l'aide d'Isaac Gym, puis déployer les politiques entraînées sur du matériel physique ou d'autres simulateurs via un flux de travail Sim2Real standard.
**Comment ça marche :** Le framework étend legged_gym de l'ETH Zurich avec des configurations spécifiques aux robots (définitions des tâches, paramètres du terrain, fonctions de récompense) pour les quadrupèdes et humanoïdes Unitree. L'entraînement s'exécute dans NVIDIA Isaac Gym avec des algorithmes d'apprentissage par renforcement basés sur PyTorch (rsl_rl). Les politiques sont validées dans MuJoCo via deploy_mujoco pour le transfert sim-to-sim, puis déployées sur les robots réels via deploy_real (Python + unitree_sdk2_python sur DDS pour les robots plus récents, ou UDP pour les modèles hérités) et des wrappers C++ optionnels. Langage principal : Python pour l'entraînement/inférence ; C++ pour le déploiement matériel temps réel.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe les robots Go2, H1, G1 et B2 que ce codebase cible. Le pipeline de déploiement intègre unitree_sdk2_python d'Unitree pour communiquer avec ces robots sur DDS.
**Équivalent occidental :** Isaac Lab (NVIDIA), Gym + baselines3 / Stable-Baselines3, paquets ROS MobileRobots
**Maturité :** Expérimental (★ 3722, 627 forks, mis à jour 2025-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_rl_gym
---
