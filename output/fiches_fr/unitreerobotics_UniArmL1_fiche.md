---
## unitreerobotics/UniArmL1
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 74/100
**Problème résolu :** Fournir un framework de téléopération pour manipulateur 6-DDL léger avec collecte de données standardisée pour l'apprentissage par imitation. Les datasets collectés s'intègrent directement avec unitree_lerobot pour l'entraînement et le déploiement sans prétraitement manuel.
**Comment ça marche :** Système de téléopération basé sur Python supportant trois modes d'entrée (contrôleur VR via application XRoboToolkit, clavier, leader-suiveur double-bras) communicant avec le bras UniArmL1 par ports série. Enregistre les angles articulaires et les images de caméra à fréquence configurable (50 Hz par défaut) dans des datasets standard compatibles avec Hugging Face LeRobot. Utilise URDF pour la cinématique du bras et Meshcat pour la visualisation ; dépend d'outils compatibles PyBullet/Drake pour la simulation.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes, des humanoïdes et le manipulateur Z1 ; UniArmL1 est un bras 6-DDL léger d'architecture open-source qui étend l'écosystème robotique d'Unitree. Le pipeline de données s'intègre avec unitree_lerobot, la branche d'apprentissage par imitation d'Unitree de Hugging Face LeRobot.
**Équivalent occidental :** Isaac Gym avec tâches de manipulation (NVIDIA), codebase de téléopération Mobile ALOHA
**Maturité :** Actif (★ 39, 8 forks, mis à jour 2026-08)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/UniArmL1
---
