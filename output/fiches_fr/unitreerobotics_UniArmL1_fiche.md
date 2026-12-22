---
## unitreerobotics/UniArmL1
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 74/100
**Problème résolu :** Fournit un framework de téléopération léger pour un bras robotique 6-DDL avec trois modes de contrôle (contrôleur VR, clavier, maître-esclave) et un pipeline standardisé de collecte de données qui s'intègre directement à l'entraînement par apprentissage par imitation via unitree_lerobot.
**Comment ça marche :** Système de téléopération basé sur Python supportant l'entrée VR (via XRoboToolkit sur casques VR Pico), l'entrée clavier et le mirroring physique de bras maître. La collecte de données enregistre les angles articulaires et les images caméra à une fréquence configurable (50 Hz par défaut) sur disque. Utilise des modèles URDF pour la cinématique du bras et Meshcat pour la visualisation 3D optionnelle. La communication série (RS-232/USB-vers-série) connecte le matériel du bras UniArmL1 ; les ensembles de données collectés sont formatés pour consommation directe par unitree_lerobot (framework LeRobot HuggingFace).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est un fabricant chinois de robots quadrupèdes et humanoïdes. L'UniArmL1 est le propre bras 6-DDL open-source d'Unitree avec composants imprimables en 3D et intégration dans l'écosystème Unitree ; les ensembles de données collectés alimentent unitree_lerobot, le pipeline d'apprentissage par imitation d'Unitree.
**Équivalent occidental :** PyBullet avec extensions de téléopération (CMU), liaisons robotiques Pybind11 (open-source), base de code de téléopération Mobile ALOHA (Stanford)
**Maturité :** Actif (★ 39, 8 forks, mis à jour 2026-08)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/UniArmL1
---
