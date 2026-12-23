---
## unitreerobotics/unitree_rl_mjlab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 77/100
**Problème résolu :** Entraîner des politiques d'apprentissage par renforcement pour robots bipèdes et humanoïdes Unitree en utilisant la simulation physique MuJoCo, puis déployer les politiques entraînées sur du matériel réel via transfert sim-to-real. Fournit des environnements spécifiques à des tâches (suivi de vélocité, imitation de mouvement) et un workflow de bout en bout depuis la simulation jusqu'à l'exécution en monde réel.
**Comment ça marche :** Construit sur mjlab, qui encapsule la simulation physique MuJoCo-Warp avec une API de style Isaac Lab pour la définition de tâches et l'entraînement. L'entraînement utilise RSL-RL (bibliothèque d'apprentissage par renforcement) avec PyTorch sur CPU/GPU, exécutant 4096+ environnements parallèles. Supporte 8 morphologies de robots Unitree : GO2, A2, AS2, G1, R1, H1_2, H2, H2X. Le workflow est Train (sim MuJoCo) → Play (rejoue de politique) → Sim2Real (déploiement sur robots réels via SDK Unitree). Python 3.10–3.13 ; MuJoCo 3.11, RSL-RL 5.4.2.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes et humanoïdes (série GO2, G1, H1, H2) pour lesquels ce dépôt fournit une infrastructure d'entraînement par apprentissage par renforcement. Les politiques entraînées ici sont déployées via la propre unitree_sdk2 d'Unitree (pile de communication basée sur DDS) sur des robots de production.
**Équivalent occidental :** Aucun — il s'agit du package de tâches Unitree pour mjlab
**Maturité :** Stable (★ 770, 260 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_mjlab
---
