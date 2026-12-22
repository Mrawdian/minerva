---
## unitreerobotics/unitree_lerobot
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Activer l'entraînement et le déploiement de politiques d'apprentissage par imitation sur le matériel humanoïde Unitree et les mains dextres à l'aide du framework LeRobot, avec des outils de conversion de données et validation d'inférence en conditions réelles pour le robot G1 avec les mains Dex1/Dex3/BrainCo/Inspire1.
**Comment ça marche :** Un fork de LeRobot (framework d'apprentissage par imitation de Hugging Face, écrit en Python) intégré au SDK2 d'Unitree (basé sur DDS) pour la collecte de données, la conversion et le déploiement de modèles. Inclut un module utils pour le traitement des données Unitree, un module eval_robot pour l'inférence sur machine réelle et la vérification de simulation via Isaac Lab. Prend en charge les politiques LeRobot (pi05, groot) et plusieurs backends de mains dextres ; s'appuie sur PyTorch pour l'entraînement.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe l'humanoïde G1 et les effecteurs finaux Dex1/Dex3 ; ce référentiel adapte le framework LeRobot amont à leur matériel via unitree_sdk2_python, qui utilise DDS/CycloneDDS pour la communication du robot.
**Équivalent occidental :** PyBullet avec des exemples d'apprentissage par imitation, des référentiels d'apprentissage basés sur Gym, dérivés d'ALOHA/Mobile ALOHA
**Maturité :** Stable (★ 797, 147 forks, mis à jour 2026-05)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_lerobot
---
