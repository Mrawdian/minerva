---
## unitreerobotics/R1-7A
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Activer la téléopération de bras robot mono et dual 7-axes (R1-7A) à l'aide de contrôleurs PICO VR avec enregistrement multi-caméra synchronisé et rejeu de trajectoire en simulation ou sur matériel réel.
**Comment ça marche :** Cadre de téléopération basé sur Python utilisant les contrôleurs PICO XR pour le suivi de la pose du bras via XRoboToolkit; enregistre les états articulaires et les flux multi-caméra au format MCAP; prend en charge la simulation MuJoCo et le rejeu matériel en temps réel à 90 Hz boucle de contrôle et observation caméra 30 Hz. Les dépendances incluent Unitree SDK, MuJoCo, ROS2 (environnement conda), et modules série USB-to-485 4-canaux pour la communication matériel.
**Spécificité chinoise :** Développé par Unitree Robotics, un fabricant chinois de systèmes robotiques quadrupèdes et humanoides; cible les bras R1-7A propriétaires Unitree et les préhenseurs Dex1. Aucune conformité aux normes chinoises citée; l'intégration principale est avec l'SDK moteur et les écosystèmes matériel propres à Unitree.
**Équivalent occidental :** Aucun équivalent direct connu — spécifique au matériel Unitree; grossièrement comparable aux cadres de téléopération pour bras UR / ABB via ROS, mais l'intégration de Unitree avec PICO XR et la capture de données basée sur MCAP est distincte.
**Maturité :** Actif (★ 13, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/R1-7A
---
