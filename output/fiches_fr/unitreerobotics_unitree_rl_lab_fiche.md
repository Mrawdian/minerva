---
## unitreerobotics/unitree_rl_lab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Fournit des environnements d'entraînement par apprentissage par renforcement pour les robots humanoides et quadrupèdes Unitree (Go2, H1, G1) construits sur le simulateur IsaacLab de NVIDIA, avec support de la validation sim-vers-sim via MuJoCo et du déploiement sim-vers-réel via unitree_sdk2.
**Comment ça marche :** Environnements RL basés sur Python construits sur IsaacLab (qui encapsule Isaac Sim) ; inclut des modèles de robots pour Go2, H1 et G1-29dof ; entraîne les politiques en utilisant l'apprentissage par renforcement ; valide sur le simulateur MuJoCo ; déploie via des contrôleurs de robots C++ (compilés avec CMake) qui communiquent avec le matériel via DDS par unitree_sdk2. Dépendances : libyaml-cpp, libboost, Eigen, libspdlog, libfmt, unitree_sdk2, unitree_mujoco.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est le fabricant des robots humanoides Go2, H1 et G1 ; ce dépôt fournit le cadre officiel d'entraînement RL pour les plateformes bipèdes et humanoides propriétaires d'Unitree via leur unitree_sdk2 open-source.
**Équivalent occidental :** legged_gym (ETH Zurich), Isaac Gym / Isaac Lab (NVIDIA)
**Maturité :** Stable (★ 1508, 361 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_lab
---
