---
## unitreerobotics/Unitree-Motor-Assistant
**Type :** Tool
**Domaine :** Edge AI
**Score de pertinence :** 59/100
**Problème résolu :** Fournit un utilitaire de débogage et de configuration pour poste de travail Windows destiné aux modèles de moteurs Unitree (J288/S288, IM6014), éliminant le besoin d'interagir avec ces actionneurs via des commandes série brutes ou des outils en ligne de commande propriétaires.
**Comment ça marche :** Application GUI basée sur Qt 6.6.3 (C++) qui lie dynamiquement les bibliothèques Qt sous LGPLv3 ; s'exécute uniquement sur Windows ; communique avec les moteurs Unitree via des interfaces série ; n'inclut aucun composant d'exécution embarqué ou de noyau, uniquement une interface de diagnostic et de configuration côté hôte.
**Spécificité chinoise :** Hébergé sur Gitee par unitreerobotics (Unitree Robotics, un fabricant chinois de robots quadrupèdes) ; les modèles de moteurs (J288, S288, IM6014) sont des matériels propriétaires Unitree ; aucune intégration documentée avec les fournisseurs de jeux de puces chinois plus larges ou les plateformes cloud.
**Équivalent occidental :** ROS2 Motor Control (utilitaires de débogage de moteur open-source génériques), ou des outils spécifiques aux fournisseurs tels que MaxonMotor EPOS Studio (suite propriétaire de réglage de moteur basée sur Windows)
**Maturité :** Actif (★ 2, 3 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/Unitree-Motor-Assistant
---
