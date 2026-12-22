---
## unitreerobotics/unitree-app-templates
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 45/100
**Problème résolu :** Fournit un modèle standardisé et un cadre d'empaquetage permettant aux développeurs de créer et déployer des applications pour les robots Unitree (G1, etc.) via une infrastructure de magasin d'applications basée sur Docker. Démontre l'intégration de politiques d'apprentissage par imitation avec les API de contrôle du robot.
**Comment ça marche :** Le référentiel contient des projets d'exemple (contrôleur C++ + service Python) qui communiquent avec les robots Unitree via la bibliothèque unitree_sdk2 sur le middleware DDS (CycloneDDS). Les applications sont conteneurisées à l'aide de Docker avec une configuration metadata.yaml ; le point d'entrée doit exposer un service HTTP sur le port 80. La démonstration G1 Mimic Learning montre le contrôle basé sur une politique en exécutant un serveur de commandes Python qui s'interface avec le SDK du robot.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go2, B2, H1, G1). Ce référentiel fournit le cadre officiel du modèle d'application pour l'écosystème propriétaire App Store d'Unitree, ciblant leurs robots qui communiquent via unitree_sdk2 et les protocoles basés sur DDS.
**Équivalent occidental :** SDK Boston Dynamics (Boston Dynamics), Spot SDK (Boston Dynamics), Pile logicielle robot ANYmal (ANYbotics)
**Maturité :** Expérimental (★ 22, 8 forks, mis à jour 2026-06)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree-app-templates
---
