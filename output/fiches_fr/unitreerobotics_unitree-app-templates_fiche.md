---
## unitreerobotics/unitree-app-templates
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 45/100
**Problème résolu :** Fournit des applications modèles et des scaffolding d'empaquetage pour les développeurs afin de construire et déployer rapidement des applications sur l'Unitree App Store pour les robots Unitree (G1, H1, Go2, B2, etc.). Inclut un exemple concret de politiques de contrôle d'apprentissage par imitation pour la locomotion humanoïde.
**Comment ça marche :** Monorepo contenant des modèles d'applications basés sur Docker avec des contrôleurs C++ et Python. Le g1_mimic_demo utilise Python pour exécuter un serveur de commandes interfaçant avec le robot humanoïde G1 d'Unitree via unitree_sdk2 (qui utilise DDS/CycloneDDS pour la communication). Les applications sont empaquetées comme des conteneurs Docker avec des manifestes metadata.yaml et doivent exposer un service HTTP sur le port 80. Les dépendances incluent unitree_sdk2 et l'environnement d'exécution Python; aucun composant d'inférence sur l'appareil ou d'Edge AI n'est décrit dans le README.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go1, Go2, B1, B2, A1) et des humanoïdes (H1, G1). Ce dépôt fournit des modèles spécifiquement pour l'écosystème propriétaire Unitree App Store et démontre le contrôle de l'humanoïde G1.
**Équivalent occidental :** Boston Dynamics SDK, paquets ROS Clearpath Robotics, pile logicielle ANYmal
**Maturité :** Expérimental (★ 22, 8 forks, mis à jour 2026-06)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree-app-templates
---
