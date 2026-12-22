---
## unitreerobotics/unitree_rl_gym
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Fournit un framework d'entraînement et de déploiement d'apprentissage par renforcement pour les robots quadrupèdes et humanoïdes Unitree (Go2, G1, H1). Permet d'entraîner des politiques de locomotion dans un simulateur physique (environnement Gym basé sur MuJoCo) et de les déployer sur du matériel physique via un workflow sim-to-real.
**Comment ça marche :** Construit sur legged_gym (simulation de quadrupède ETH Zurich), rsl_rl (algorithmes d'apprentissage par renforcement) et le moteur physique MuJoCo. Le pipeline d'entraînement exécute des scripts Python pour optimiser les politiques de réseau de neurones avec façonnage de récompense; les modèles entraînés sont exportés et déployés sur les robots via unitree_sdk2_python sur DDS. Le déploiement supporte à la fois l'inférence Python et les binaires C++ pour le contrôle temps réel. Aucune architecture CPU spécifique mentionnée; le déploiement cible le matériel robot propriétaire de Unitree avec communication basée sur le réseau.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est un fabricant chinois de robots quadrupèdes et humanoïdes. Le framework est adapté pour entraîner et déployer des politiques sur les robots de génération actuelle de Unitree (Go2, B2, H1, G1) via son interface unitree_sdk2_python et communique avec les robots via middleware DDS.
**Équivalent occidental :** legged_gym (Robotique ETH Zurich / Leggedrobotics), Isaac Sim + Isaac Manipulator (NVIDIA), MoveIt (Open Robotics)
**Maturité :** Expérimental (★ 3722, 627 forks, mis à jour 2025-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_rl_gym
---
