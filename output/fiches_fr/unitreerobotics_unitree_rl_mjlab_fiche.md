---
## unitreerobotics/unitree_rl_mjlab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 77/100
**Problème résolu :** Entraîner des politiques d'apprentissage par renforcement pour les robots quadrupèdes Unitree (GO2, G1, H1_2, H2, H2X, A2, AS2, R1) en simulation MuJoCo et les déployer sur du matériel réel via transfert sim-vers-réel. Fournit une alternative légère à NVIDIA Isaac Gym en combinant les abstractions RL modulaires de mjlab avec la physique MuJoCo-Warp.
**Comment ça marche :** Construit sur mjlab (qui adapte l'API d'Isaac Lab à MuJoCo), utilise MuJoCo 3.11 et MuJoCo-Warp pour la simulation physique, intègre RSL-RL 5.4.2 pour l'optimisation de politiques. L'entraînement utilise l'interaction d'agents basée sur des récompenses ; les politiques sont enregistrées comme modèles PyTorch (points de contrôle .pt) et rejouées en simulation (phase « Play ») avant déploiement sur les robots Unitree. Supporte Python 3.10–3.13 ; aucun code embarqué bas niveau ni architectures CPU spécifiques ne sont cités.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des robots quadrupèdes et humanoïdes (GO2, G1, H1, H2, A2, AS2, R1) avec des actionneurs et capteurs propriétaires. Ce dépôt fournit une infrastructure d'entraînement RL spécifiquement pour les plateformes de robots Unitree, permettant le transfert de politiques sim-vers-réel vers le matériel Unitree réel.
**Équivalent occidental :** legged_gym (ETH Zurich), Isaac Gym / Isaac Lab (NVIDIA), cadre de déploiement Diffusion Policy (Université Columbia)
**Maturité :** Stable (★ 770, 259 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_mjlab
---
