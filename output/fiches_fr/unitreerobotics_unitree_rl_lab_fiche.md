---
## unitreerobotics/unitree_rl_lab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Fournit des environnements d'entraînement par apprentissage par renforcement pour les robots humanoïdes et quadrupèdes Unitree (Go2, H1, G1) construits sur NVIDIA Isaac Lab, permettant le développement de politiques et le transfert sim-to-real via des contrôleurs C++ compilés.
**Comment ça marche :** Le dépôt définit les morphologies de robots et les tâches RL en Python en utilisant le framework de simulation d'Isaac Lab ; les politiques sont entraînées en simulation accélérée par GPU, exportées et compilées en binaires de contrôle C++ via unitree_sdk2 (qui utilise DDS pour la communication robotique en temps réel). L'entraînement s'appuie sur PyTorch au sein d'Isaac Lab ; le déploiement est d'abord validé dans MuJoCo (unitree_mujoco) pour les vérifications sim-to-sim, puis transféré aux robots réels via Ethernet. La base de code est Python + C++ avec des scripts de compilation CMake.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit les robots Go2, H1 et G1, qui sont contrôlés via unitree_sdk2 (le SDK open-source d'Unitree utilisant le middleware DDS). Ce lab intègre les actionneurs modulaires et la pile de capteurs d'Unitree dans le moteur physique d'NVIDIA pour la recherche en contrôle humanoïde et quadrupède.
**Équivalent occidental :** Aucun — il s'agit du package de tâches d'Unitree pour Isaac Lab (NVIDIA)
**Maturité :** Stable (★ 1508, 361 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_lab
---
