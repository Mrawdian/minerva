---
## unitreerobotics/xr_teleoperate
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 78/100
**Problème résolu :** Activer la téléopération à distance des robots humanoïdes Unitree (H1, H1.2, H2, R1) à partir de casques XR (Apple Vision Pro, Meta Quest, PICO) en traduisant l'entrée spatiale des contrôleurs de réalité étendue en commandes articulaires de robot via un relais PC Linux.
**Comment ça marche :** Architecture basée sur Python avec trois composants principaux : (1) televuer—serveur WebRTC/HTTPS pour la connexion sécurisée des appareils XR ; (2) teleimager—module de diffusion vidéo utilisant PyTurboJPEG et ZMQ pour un flux caméra à très faible latence ; (3) unitree_sdk2_python—SDK Robot pour communiquer avec les robots Unitree sur le réseau. Le déploiement nécessite Ubuntu 20.04+, un environnement conda, Pinocchio 3.1.0 pour la cinématique, et une intégration optionnelle de simulation Isaac Lab. L'entrée du contrôleur de main BrainCo est prise en charge à partir de la v1.6.
**Spécificité chinoise :** Hébergé sur GitHub par unitreerobotics (Unitree Robotics est une entreprise chinoise de robotique basée à Hangzhou) ; aucun lien technique particulier avec les fournisseurs de puces ou normes chinoises au-delà de l'origine géographique de l'éditeur.
**Équivalent occidental :** OpenTeleVision (implémentation de référence pour la téléopération), ROS 2 + MoveIt (pile alternative de planification des mouvements), pipeline de simulation Gazebo
**Maturité :** Stable (★ 1763, 372 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/xr_teleoperate
---
