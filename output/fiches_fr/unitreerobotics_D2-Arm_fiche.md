---
## unitreerobotics/D2-Arm
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 62/100
**Problème résolu :** Fournir une interface de contrôle unifiée et l'intégration ROS pour le bras robotique D2. Le SDK abstrait la planification de mouvement articulaire, le contrôle de la pince, les mises à jour du micrologiciel et l'identification de charge utile dans une API Python ; ArmEcho est une interface de supervision basée sur le web ; le package URDF permet la simulation et la planification dans les écosystèmes ROS.
**Comment ça marche :** Le package de livraison contient quatre composants principaux : (1) SDK Python distribué sous forme de wheels cp310-abi3 spécifiques à l'architecture pour x86_64 et aarch64 (couvrant Python 3.10–3.12), communiquant via UDP (par défaut) ou série USB ; (2) ArmEcho, une application de contrôle de supervision basée sur le web livrée sous forme d'images Docker (archives tar x86_64/aarch64) écoutant sur le port 8000 ; (3) package de modèle URDF pour ROS (catkin) avec maillages et fichiers de lancement ; (4) documentation API et 13 exemples exécutables (configuration minimale, souscription d'état, contrôle de la pince, mise à niveau du micrologiciel, contrôle brut MIT, mouvement cartésien, contrôle servo, apprentissage/replay, identification de charge utile, modes de mouvement, lecture TCP, gestion des erreurs). Le bras se connecte à un hôte de contrôle Linux (Ubuntu 22.04 recommandé) et supporte le contrôle articulaire 7 DOF avec pince parallèle.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique ce bras D2 dans le cadre de son écosystème de robots humanoïdes et quadrupèdes. La livraison du SDK cible les hôtes Linux x86_64/ARM64 standards sans dépendance envers les services cloud propriétaires chinois ou les chipsets propriétaires.
**Équivalent occidental :** MoveIt (Open Robotics), SDK Universal Robots (Universal Robots), SDK Baxter/Sawyer de Rethink Robotics (archivé), API RobotStudio d'ABB (ABB)
**Maturité :** Actif (★ 1, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/D2-Arm
---
