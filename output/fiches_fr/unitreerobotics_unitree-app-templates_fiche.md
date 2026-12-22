---
## unitreerobotics/unitree-app-templates
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 45/100
**Problème résolu :** Fournit des applications modèles et des directives d'empaquetage Docker permettant aux développeurs de déployer des logiciels personnalisés sur les robots Unitree (G1, Go2, B2, etc.) via l'Unitree App Store, en abstrayant la complexité du déploiement derrière une interface de service HTTP standardisée.
**Comment ça marche :** Structure de monorepo avec des projets d'exemple (G1 Mimic Learning Demo en C++ et Python) qui implémentent des stratégies de contrôle de robot ; les applications sont conteneurisées à l'aide de Docker et doivent exposer un service HTTP sur le port 80 avec des métadonnées définies en YAML. La démo G1 démontre l'apprentissage par imitation pour le contrôle des robots humanoïdes utilisant des stratégies entraînées hors ligne.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) développe des robots quadrupèdes (Go2, B2) et humanoïdes (G1, H1) qui communiquent via unitree_sdk2 sur DDS ; ce référentiel de modèles permet aux développeurs tiers de construire et déployer des applications pour l'écosystème de robots propriétaires d'Unitree.
**Équivalent occidental :** Boston Dynamics SDK (Boston Dynamics), pile de navigation ROS 2 (Open Robotics), MoveIt (PickNik Robotics)
**Maturité :** Expérimental (★ 22, 8 forks, mis à jour 2026-06)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree-app-templates
---
