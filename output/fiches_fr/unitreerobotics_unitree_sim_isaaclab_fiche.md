---
## unitreerobotics/unitree_sim_isaaclab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 71/100
**Problème résolu :** Fournit un environnement de simulation pour les robots humanoïdes et mobiles Unitree (H2-D, R1, G1) utilisant NVIDIA Isaac Lab, avec une communication basée sur DDS correspondant aux interfaces des robots réels pour permettre la téleopération, la collecte de données et la validation des algorithmes de contrôle sans nécessiter de matériel physique.
**Comment ça marche :** Construit sur NVIDIA Isaac Lab 3.0 avec Isaac Sim 6.2 ; simule les robots Unitree (G1 29-DoF, G1-D, R1-7A, R1-A7-D, H2-D) avec effecteurs finaux configurables (pinces Dex1, Dex3, LinkerHand). Implémente DDS (CycloneDDS 0.10.x) pour la commande/rétroaction des robots correspondant au protocole unitree_sdk2 ; Python 3.12 avec PyTorch 2.11.0 (CUDA 13.0) ; utilise teleimager (sous-module serveur d'images) pour la diffusion en continu des données de perception. Les définitions de tâches couvrent les scénarios de manipulation à domicile, en supermarché et en usine avec des modes de contrôle au niveau des articulations et du corps entier (manipulation mobile).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) développe les humanoïdes H2-D, R1 et G1, les manipulateurs mobiles G1-D et R1-A7-D, et les effecteurs finaux Dex1/Dex3 ; ce projet étend leur unitree_sdk2 open-source (qui utilise CycloneDDS et les protocoles UDP/DDS) dans un cadre de simulation unifié compatible à la fois avec la recherche (Isaac Lab) et la production (sujets DDS des robots réels).
**Équivalent occidental :** Isaac Sim / Isaac Lab (NVIDIA), Gazebo (Open Robotics), PyBullet (Google DeepMind)
**Maturité :** Stable (★ 586, 174 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
