---
## unitreerobotics/unitree_rl_gym
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Entraîner des politiques de locomotion pour les robots quadrupèdes et humanoïdes Unitree (Go2, H1, H1_2, G1) dans NVIDIA Isaac Gym en utilisant l'apprentissage par renforcement, puis déployer les politiques entraînées sur les robots physiques via la communication DDS.
**Comment ça marche :** Framework d'entraînement basé sur Python construit sur legged_gym (ETH Zurich) et NVIDIA Isaac Gym ; utilise des algorithmes RL de style PPO via rsl_rl (Robotic Systems Lab). L'entraînement génère des politiques en PyTorch ; le chemin de déploiement utilise unitree_sdk2_python (middleware DDS) pour communiquer avec les robots physiques via Ethernet. MuJoCo inclus uniquement pour la validation sim-to-sim. Un exemple C++ unique pour G1 utilise LibTorch pour l'inférence ; le déploiement principal reste Python.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe les robots quadrupède Go2 et humanoïdes H1/G1 que ce framework cible. Le référentiel intègre unitree_sdk2_python d'Unitree pour déployer les politiques entraînées sur ces robots via DDS.
**Équivalent occidental :** Aucun — il s'agit de l'adaptation propre d'Unitree de legged_gym (ETH Zurich)
**Maturité :** Expérimental (★ 3722, 626 forks, mis à jour 2025-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_rl_gym
---
