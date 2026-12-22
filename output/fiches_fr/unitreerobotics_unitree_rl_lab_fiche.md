---
## unitreerobotics/unitree_rl_lab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Fournit des environnements d'entraînement par apprentissage par renforcement pour les robots humanoïdes et quadrupèdes Unitree (Go2, H1, G1) construits sur IsaacLab d'NVIDIA, avec support pour la validation sim-to-sim utilisant MuJoCo et déploiement direct sim-to-real via unitree_sdk2.
**Comment ça marche :** Le projet encapsule IsaacLab d'NVIDIA (simulation physique accélérée par GPU) pour définir des tâches d'entraînement RL pour robots Unitree. Il inclut des définitions de tâches basées sur Python et des configurations pour l'entraînement de politiques, plus des contrôleurs de robot C++ (utilisant unitree_sdk2 pour la communication matérielle via DDS et unitree_mujoco pour la simulation MuJoCo). Les robots supportés sont le quadrupède Go2, les humanoïdes H1 et G1-29dof. Le déploiement utilise des contrôleurs compilés avec CMake qui se lient contre unitree_sdk2 pour commander le robot réel via Ethernet.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique le quadrupède Go2, les robots humanoïdes H1 et G1, ainsi que leurs propres actionneurs et capteurs. Le référentiel intègre unitree_sdk2 d'Unitree (qui utilise DDS pour la communication avec le robot) et unitree_mujoco pour l'entraînement et la validation basés sur la physique.
**Équivalent occidental :** legged_gym (ETH Zurich), Isaac Gym / Isaac Lab (NVIDIA)
**Maturité :** Stable (★ 1508, 361 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_lab
---
