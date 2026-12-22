---
## unitreerobotics/R1-7A
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Activer la téléopération et la collecte de données d'apprentissage par imitation pour les manipulateurs monobar et double-bras Unitree R1-7A en utilisant des contrôleurs de main PICO VR, avec enregistrement multi-caméra synchronisé et relecture de trajectoire en simulation ou sur matériel réel.
**Comment ça marche :** Framework de téléopération basé sur Python qui connecte les poses de main PICO VR à la cinématique du bras Unitree R1-7A via le suivi de pose relative ; enregistre les commandes articulaires, les retours moteurs et les flux multi-caméra au format MCAP ; relit les trajectoires en simulation MuJoCo ou sur matériel réel à une fréquence de contrôle de 90 Hz et une fréquence d'observation d'image de 30 Hz. Utilise XRoboToolkit pour l'entrée XR, Placo pour la cinématique inverse, MuJoCo pour la simulation et les bibliothèques Unitree SDK pour le contrôle du bras et de la pince (Dex1) via interfaces série/485.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique le bras à sept axes R1-7A, la pince Dex1, et les contrôleurs moteurs propriétaires avec communication série 485 intégrée ; ce dépôt démontre la collecte de données pour l'entraînement de politiques d'apprentissage par imitation sur matériel Unitree.
**Équivalent occidental :** Mobile ALOHA (Stanford) — téléopération et relecture de trajectoire pour la manipulation double-bras avec interface VR ; LeRobot (Hugging Face) — framework de collecte de données et d'entraînement de politiques pour l'apprentissage robotique ; Isaac Lab (NVIDIA) — environnement de simulation et de contrôle de robot
**Maturité :** Actif (★ 13, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/R1-7A
---
