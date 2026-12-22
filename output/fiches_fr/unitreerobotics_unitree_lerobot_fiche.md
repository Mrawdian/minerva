---
## unitreerobotics/unitree_lerobot
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Activer l'entraînement et l'inférence de politiques d'apprentissage par imitation sur les robots humanoides Unitree et les robots à main dextère en utilisant le framework LeRobot, avec des utilitaires de conversion de datasets et une validation de déploiement en monde réel pour G1, Dex1, Dex3 et autres effecteurs Unitree.
**Comment ça marche :** Le référentiel forke LeRobot (framework d'apprentissage par imitation de Hugging Face) au commit 0878c68 et ajoute des modules spécifiques à Unitree : outils de conversion de données pour l'alignement de datasets multi-robots, vérification d'inférence via unitree_sdk2_python (communication basée sur DDS), et intégration avec la simulation Isaac Lab pour les robots Unitree. Les composants principaux sont la boucle d'entraînement LeRobot (Python, PyTorch), le SDK Unitree pour le contrôle temps réel du robot, et les scripts de replay/évaluation pour le humanoïde G1 et les mains Dex1/Dex3. Supporte la version 2.0+ du dataset LeRobot, v3.0, et les politiques incluant PI05 et GROOT.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes et humanoides (G1, B2, H1, etc.) et des effecteurs à main dextère (Dex1, Dex3) ; ce référentiel fournit l'infrastructure d'entraînement et de déploiement pour l'apprentissage par imitation sur leur matériel en utilisant le protocole middleware DDS standardisé dans unitree_sdk2.
**Équivalent occidental :** Isaac Lab (NVIDIA) avec exemples de téléopération spécifiques aux robots et d'apprentissage par imitation (NVIDIA), codebase Mobile ALOHA (Stanford), dérivés Dex-RL/ALOHA pour le contrôle multi-bras
**Maturité :** Stable (★ 797, 147 forks, mis à jour 2026-05)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_lerobot
---
