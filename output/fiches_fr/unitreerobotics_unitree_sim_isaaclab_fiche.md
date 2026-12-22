---
## unitreerobotics/unitree_sim_isaaclab
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 71/100
**Problème résolu :** Fournir un environnement de simulation pour les robots Unitree (H2-D, R1-A7-D, R1-7A, G1-D, G1 29-DoF) qui reproduit les interfaces de communication DDS des robots réels, permettant la réutilisation du code entre la simulation et le matériel, la collecte de données basée sur la téleopération et la validation de l'apprentissage par renforcement sans modifier le code de contrôle.
**Comment ça marche :** Construit sur NVIDIA Isaac Lab 3.0 et Isaac Sim 6.2, implémenté en Python 3.12 avec PyTorch 2.1.1 (CUDA 13.0). Prend en charge plusieurs morphologies de robots Unitree avec conversion URDF vers USD, variantes d'effecteurs (pinces Dex1/Dex2-5/Dex3, LinkerHand O6) et mirroring de sujets CycloneDDS (`rt/lowcmd`, `rt/highcmd`) correspondant au domaine DDS 1 du robot réel. Inclut des définitions de tâches pour des scènes de maison, supermarché et usine ; s'intègre à xr_teleoperate pour la collecte de données de téleopération et teleimager (sous-module de serveur d'images) pour la rétroaction visuelle.
**Spécificité chinoise :** Hébergé par unitreerobotics (filiale d'Unitree) ; aucune conformité particulière à des composants informatiques ou normes chinoises au-delà du fait que l'auteur soit une entreprise chinoise de robotique. Le projet cible une infrastructure générale Linux/CUDA plutôt que des composants ou des cadres de conformité spécifiques à la Chine.
**Équivalent occidental :** NVIDIA Omniverse Isaac Sim (implémentation de référence du fournisseur), Gazebo (simulateur de robots open-source), V-REP/CoppeliaSim
**Maturité :** Stable (★ 586, 174 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
