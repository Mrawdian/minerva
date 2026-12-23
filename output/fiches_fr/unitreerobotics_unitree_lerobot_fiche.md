---
## unitreerobotics/unitree_lerobot
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Activer l'entraînement et l'évaluation de politiques d'apprentissage par imitation sur les robots humanoïdes et manipulateurs Unitree en utilisant le framework LeRobot ; convertir les ensembles de données de téléopération Unitree au format LeRobot et déployer les modèles entraînés pour l'inférence sur robot réel sur G1 et Z1.
**Comment ça marche :** Wrapper Python autour de LeRobot (inclus en tant que sous-module git au commit 0878c68) qui ajoute la conversion de données spécifique à Unitree, le déploiement de modèles et l'évaluation sur robot réel. Le répertoire `utils/` contient des outils de conversion de données pour transformer les ensembles de données de téléopération Unitree (JSON brut + images) au format LeRobot dataset v3.0 ; `eval_robot/` exécute l'inférence sur les robots G1 physiques via la bibliothèque unitree_sdk2_python (communication basée sur DDS). Supporte les politiques d'apprentissage par imitation incluant PI05 et GrOOT. Pas de C++, dépendance Python pure au pipeline d'entraînement basé sur PyTorch de LeRobot.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe des robots humanoïdes et quadrupèdes incluant l'humanoïde G1 et des mains dextères (Dex1, Dex3) ; ce référentiel s'intègre avec le SDK open-source unitree_sdk2_python pour la communication DDS avec G1 et convertit également les ensembles de données pour les manipulateurs Z1, avec support expérimental pour les robots Inspire et les mains dextères BrainCo.
**Équivalent occidental :** Aucun — il s'agit de la couche d'intégration Unitree pour LeRobot (Hugging Face)
**Maturité :** Stable (★ 797, 147 forks, mis à jour 2026-05)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_lerobot
---
