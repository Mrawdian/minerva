---
## unitreerobotics/unitree_rl_mjlab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 77/100
**Problème résolu :** Entraîner les politiques de locomotion et de suivi de mouvement pour les robots Unitree (GO2, G1, H1_2, H2, H2X, A2, AS2, R1) en simulation MuJoCo et les déployer sur du matériel physique. Fournit des abstractions et des implémentations de référence pour les tâches de suivi de vélocité et d'imitation de mouvement à corps complet.
**Comment ça marche :** Construit sur mjlab (un cadre RL léger combinant l'API d'Isaac Lab avec la physique MuJoCo), il utilise Python 3.10–3.13 avec RSL-RL 5.4.2 pour l'optimisation des politiques. L'entraînement s'exécute sur la simulation de physique MuJoCo 3.11 / MuJoCo-Warp ; les politiques entraînées sont rejouées et déployées sur les vrais robots Unitree via le SDK Unitree. La branche supermimic ajoute le suivi de mouvement à corps complet en utilisant l'algorithme SuperMimic pour la généralisation multi-séquences de mouvement.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe les robots quadrupèdes et humanoïdes GO2, G1, H1_2, H2 et H2X, qui sont les plates-formes cibles exclusives. Ce référentiel fournit le cadre officiel d'entraînement et de déploiement pour ces robots.
**Équivalent occidental :** legged_gym (ETH Zurich Robotics and Systems Lab) avec Isaac Gym (ETH Zurich), Diffusion Policy (Columbia University), Mobile ALOHA (Stanford) — bien que ceux-ci ciblent des morphologies de robots ou des environnements de simulation différents
**Maturité :** Stable (★ 770, 259 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_mjlab
---
