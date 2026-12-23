---
## unitreerobotics/unitree_lerobot
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Adapter le framework d'apprentissage par imitation LeRobot pour entraîner et valider des politiques sur des données de robot humanoïde Unitree et de main dextère, en convertissant les formats de collection propriétaires à la structure de dataset LeRobot et en évaluant les modèles entraînés sur de vrais robots G1.
**Comment ça marche :** Le dépôt encapsule LeRobot (Python, PyTorch) comme sous-module git et ajoute des modules spécifiques à Unitree : `utils/` pour la conversion de données provenant de datasets de téleopération Unitree, et `eval_robot/` pour l'inférence sur le matériel G1 via unitree_sdk2_python (communication basée sur DDS). Les politiques supportées incluent pi05 et groot de LeRobot. L'évaluation comprend la vérification en simulation via unitree_sim_isaaclab (NVIDIA Isaac Lab). La base de code cible le humanoïde G1 Unitree, les mains dextères Dex1/Dex3, les bras Z1, et les mains legacy Inspire1/BrainCo.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) est un fabricant leader de robots quadrupèdes et humanoïdes (Go1, Go2, A1, B1, B2, H1, G1) et d'effecteurs dextères. Ce dépôt intègre les pipelines d'entraînement pour les données de téleopération propriétaires d'Unitree, en utilisant leur SDK open-source unitree_sdk2_python qui communique via DDS, et valide les politiques sur du matériel Unitree réel indisponible en dehors de leur écosystème.
**Équivalent occidental :** Aucun — il s'agit de la couche d'intégration d'Unitree pour LeRobot (Hugging Face)
**Maturité :** Stable (★ 797, 147 forks, mis à jour 2026-05)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_lerobot
---
