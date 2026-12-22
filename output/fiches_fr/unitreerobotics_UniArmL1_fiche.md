---
## unitreerobotics/UniArmL1
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 74/100
**Problème résolu :** Fournir un framework de téléopération de bras robotisé 6-DDL léger avec collecte de données standardisée pour l'apprentissage par imitation ; relier les démonstrations de bras du monde réel aux pipelines d'entraînement via des formats de données unifiés compatibles avec LeRobot.
**Comment ça marche :** Système de téléopération basé sur Python supportant trois modes d'entrée (contrôleur VR via XRoboToolkit, clavier, paires de bras maître-esclave) communiquant en série/USB avec le bras UniArmL1. L'enregistrement de données à fréquence fixe capture les angles articulaires et les images de caméra ; les sorties sont au format directement compatible avec le référentiel unitree_lerobot compagnon pour l'apprentissage par imitation. La visualisation utilise Meshcat ; la cinématique du bras est gérée via URDF et géométrie MeshCat.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des quadrupèdes, des humanoïdes et des bras robotisés ; ce projet est le framework officiel de téléopération et de collecte de données pour le bras UniArmL1, conçu pour s'intégrer avec le fork propre d'Unitree en apprentissage par imitation (unitree_lerobot).
**Équivalent occidental :** ALOHA / Mobile ALOHA (Stanford)
**Maturité :** Actif (★ 39, 8 forks, mis à jour 2026-08)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/UniArmL1
---
