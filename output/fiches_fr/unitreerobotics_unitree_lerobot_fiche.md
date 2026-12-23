---
## unitreerobotics/unitree_lerobot
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Activer l'entraînement et le déploiement de politiques d'apprentissage par imitation sur les robots humanoides Unitree et les mains dextres en utilisant le framework LeRobot, avec conversion de données depuis le format de téléopération Unitree et évaluation sur robot réel G1.
**Comment ça marche :** Le dépôt encapsule LeRobot de Hugging Face (inclus comme sous-module git au commit 0878c68) avec des modules spécifiques à Unitree : un utilitaire de conversion de données (utils/) qui transforme les JSON de téléopération + images au format LeRobot dataset v3.0, et un framework d'inférence (eval_robot/) qui exécute les politiques entraînées sur un humanoid G1 via unitree_sdk2_python sur DDS. Les politiques supportées incluent Diffusion Policy, PI05 et GRooT. Les langages principaux sont Python et C++ ; les dépendances incluent LeRobot (PyTorch), unitree_sdk2_python (client DDS), et optionnellement unitree_sim_isaaclab pour la validation en simulation.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique l'humanoid G1, le bras Z1 et les mains dextres (Dex1, Dex3) avec des actionneurs propriétaires ; ce dépôt intègre la capture de mouvement et le contrôle de ces plateformes via le middleware DDS unitree_sdk2_python de l'entreprise. Le support des mains tierces (Inspire RH56, BrainCo) est également inclus.
**Équivalent occidental :** Aucun — il s'agit de la couche d'intégration Unitree pour LeRobot (Hugging Face)
**Maturité :** Stable (★ 797, 147 forks, mis à jour 2026-05)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_lerobot
---
