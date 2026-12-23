---
## unitreerobotics/unitree_sim_isaaclab [MODIFIÉ]
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 71/100
**Problème résolu :** Fournir un environnement de simulation pour robots humanoïdes et mobiles Unitree (G1, H2-D, R1-A7-D, etc.) construit sur NVIDIA Isaac Lab, permettant la collecte de données, la téléopération, la validation de modèles et l'entraînement d'agents avec la même interface de communication DDS que les robots physiques.
**Comment ça marche :** Couche de simulation basée sur Python enrobant Isaac Lab 3.0 et Isaac Sim 6.2 ; prend en charge plusieurs morphologies de robots Unitree (bases sur roues, humanoïdes, effecteurs terminaux : Dex1, Dex3, LinkerHand) via conversion URDF vers USD ; communique via CycloneDDS (domaine 1) en utilisant le même protocole de message que le SDK du robot physique (unitree_sdk2) ; intègre PyTorch (2.11.0, CUDA 13.0) pour l'inférence et l'entraînement ; supporte la téléopération via le module xr_teleoperate ; poids fournis pour la validation en simulation uniquement.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe des robots humanoïdes et quadrupèdes (G1, H1, Go2, B2) et des mains dextres (Dex1, Dex3) qui communiquent via DDS ; ce simulateur étend leur écosystème open-source unitree_sdk2, en maintenant la compatibilité de protocole pour que le code entraîné en simulation puisse être transféré vers le matériel physique.
**Équivalent occidental :** Isaac Sim / Isaac Lab (NVIDIA), Gazebo (Open Robotics), PyBullet
**Maturité :** Stable (★ 586, 174 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
