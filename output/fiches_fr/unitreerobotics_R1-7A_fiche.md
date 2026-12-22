---
## unitreerobotics/R1-7A
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Activer la téléopération et la collecte de données d'apprentissage par imitation pour le bras robotique R1-7A de Unitree en utilisant des contrôleurs VR manuels (PICO) avec enregistrement multi-caméra synchronisé et rejeu de trajectoire en simulation ou en temps réel.
**Comment ça marche :** Framework de téléopération basé sur Python qui interface les contrôleurs XR PICO vers un ou deux bras R1-7A 7-DOF et des préhenseurs Dex1 via port série (adaptateurs USB-485). Enregistre les cibles articulaires, les états moteurs et les flux vidéo multi-vue au format MCAP à une fréquence de contrôle de 90 Hz et une fréquence d'observation de 30 Hz. Supporte la simulation MuJoCo pour la visualisation de trajectoires et la lecture sur matériel réel sans matériel VR. Le point d'entrée principal est `scripts/teleop.py` avec drapeaux de mode (--right, --left, --dual, --sim) et enregistrement optionnel (--record).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est le fabricant du matériel R1-7A et Dex1. Le framework intègre le SDK de contrôle moteur de Unitree et l'interface de préhenseur via des protocoles série propriétaires.
**Équivalent occidental :** ROS2 MoveIt Commander avec Gazebo (Open Robotics), NVIDIA Isaac Sim avec Isaac SDK (NVIDIA), URScript Universal Robots avec URSim (Universal Robots)
**Maturité :** Actif (★ 13, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/R1-7A
---
