---
## unitreerobotics/unitree_rl_gym
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Fournit un framework d'entraînement par apprentissage par renforcement pour les robots quadrupèdes et humanoïdes Unitree, permettant l'entraînement de politiques dans NVIDIA Isaac Gym et le déploiement sur simulateurs (MuJoCo) et robots physiques via le SDK Unitree.
**Comment ça marche :** Basé sur legged_gym (ETH Zurich RSL), le framework utilise NVIDIA Isaac Gym pour l'entraînement RL avec algorithmes rsl_rl, MuJoCo pour la validation sim-to-sim, et unitree_sdk2_python pour le déploiement sur robot réel. L'entraînement cible les quadrupèdes (Go2) et humanoïdes (H1, G1) avec des scripts Python pour les phases train, play et deploy. Le déploiement supporte à la fois l'inférence basée sur Python sur les interfaces réseau DDS/UDP et les wrappers binaires C++ compilés via CMake.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique les robots quadrupèdes/humanoïdes Go2, B2, H1, G1 et autres ; ce dépôt fournit le pipeline officiel d'entraînement RL intégré au SDK2 propriétaire Unitree pour communiquer avec ces robots via DDS.
**Équivalent occidental :** Workflows RL Isaac Sim (NVIDIA), frameworks Learning from Demonstrations dans MuJoCo
**Maturité :** Expérimental (★ 3722, 627 forks, mis à jour 2025-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_rl_gym
---
