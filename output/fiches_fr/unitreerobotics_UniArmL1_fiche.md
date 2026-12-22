---
## unitreerobotics/UniArmL1
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 74/100
**Problème résolu :** Fournit un framework de téléopération léger pour un bras robotique 6-DDL avec collecte de données standardisée (angles articulaires + images caméra à fréquence fixe) qui s'intègre directement avec les pipelines d'entraînement par apprentissage par imitation, comblant l'écart entre la téléopération matérielle et le flux de travail ML en aval.
**Comment ça marche :** Framework basé sur Python supportant trois modes d'entrée (contrôleur VR via XRoboToolkit, clavier, leader-follower) commandant un bras 6-DDL sur ports série (par défaut /dev/ttyACM1, /dev/ttyACM2). L'enregistrement des données capture les états articulaires et les flux multi-caméra à Hz configurable (par défaut 50 Hz), générant des ensembles de données compatibles avec unitree_lerobot (fork Hugging Face LeRobot). Utilise des modèles URDF pour la cinématique et Meshcat pour la visualisation ; dépend des bibliothèques de robotique standard (scipy, numpy) et XRoboToolkit-PC-Service pour l'entrée VR.
**Spécificité chinoise :** Hébergé sur GitHub par unitreerobotics (Unitree Robotics, entreprise chinoise de robotique) ; aucune affiliation particulière avec un fournisseur de chipset chinois ou une norme — purement un framework logiciel de téléopération/collecte de données indépendant de l'implémentation silicium.
**Équivalent occidental :** LeRobot (Hugging Face), Mobile ALOHA (Stanford — téléopération Python + collecte de données pour apprentissage par imitation), PyBullet + scripts de téléopération personnalisés
**Maturité :** Actif (★ 39, 8 forks, mis à jour 2026-08)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/UniArmL1
---
