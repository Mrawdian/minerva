---
## unitreerobotics/unitree_rl_mjlab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 77/100
**Problème résolu :** Entraîner et déployer des politiques d'apprentissage par renforcement pour les robots quadrupèdes et humanoïdes Unitree en utilisant la simulation physique MuJoCo, avec transfert sim-to-real intégré via mjlab (combinant l'API d'Isaac Lab avec MuJoCo). Supporte le suivi de mouvement corps entier pour les humanoïdes comme H2X via SuperMimic.
**Comment ça marche :** Framework d'entraînement RL basé sur Python construit sur mjlab v1.6.0 et MuJoCo-Warp 3.11, utilisant RSL-RL 5.4.2 pour l'optimisation de politiques. Flux de travail : entraîner l'agent en simulation MuJoCo via des méthodes de type PPO, rejouer les politiques, puis déployer directement sur les robots Unitree (GO2, A2, AS2, G1, R1, H1_2, H2, H2X) via unitree_sdk2 ou unitree_legged_sdk. Supporte l'entraînement multi-GPU via PyTorch ; Python 3.10–3.13 requis.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est le fabricant des robots quadrupèdes et humanoïdes cibles (GO2, G1, H1_2, H2, H2X). Le dépôt s'intègre avec les kits SDK natifs d'Unitree (unitree_sdk2 basé sur DDS pour les robots plus récents) pour le déploiement en conditions réelles.
**Équivalent occidental :** Isaac Lab (NVIDIA), Dreamer (DeepMind), environnements MuJoCo gym (Google DeepMind)
**Maturité :** Stable (★ 770, 259 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_mjlab
---
