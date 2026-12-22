---
## unitreerobotics/unitree_rl_gym
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Entraîner des politiques de locomotion pour les robots quadrupèdes et humanoïdes Unitree (Go2, G1, H1) en utilisant l'apprentissage par renforcement dans NVIDIA Isaac Gym, puis déployer sur du matériel physique via un transfert sim-to-real ou une validation sim-to-sim à l'aide de MuJoCo.
**Comment ça marche :** Le framework étend le simulateur legged_gym de l'ETH Zurich avec les modèles de robots Unitree (Go2, G1, H1, H1_2). L'entraînement utilise l'RL basé sur PPO dans NVIDIA Isaac Gym (Python). Le déploiement cible les robots réels via unitree_sdk2_python (DDS/CycloneDDS pour les robots actuels) ou l'ancien unitree_legged_sdk (UDP pour les anciennes plates-formes). La validation peut acheminer les politiques via MuJoCo pour les vérifications sim-to-sim. Le déploiement inclut également des liaisons C++ pour le contrôle direct du matériel sur les robots avec calcul embarqué.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe les robots Go2, B2, H1 et G1. Le référentiel fournit une infrastructure d'entraînement et de déploiement spécifiquement pour les actionneurs propriétaires Unitree, les interfaces de capteurs et la pile de communication basée sur DDS (unitree_sdk2).
**Équivalent occidental :** Isaac Lab (NVIDIA), legged_gym (ETH Zurich), infrastructure d'entraînement DeepMimic (OpenAI/Google DeepMind)
**Maturité :** Expérimental (★ 3722, 627 forks, mis à jour 2025-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_rl_gym
---
