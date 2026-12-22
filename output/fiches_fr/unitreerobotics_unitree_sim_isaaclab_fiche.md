---
## unitreerobotics/unitree_sim_isaaclab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 71/100
**Problème résolu :** Fournit une plateforme de simulation pour les robots Unitree (bases mobiles, humanoides, manipulateurs avec mains dextères) construite sur NVIDIA Isaac Lab, permettant la collecte de données, l'intégration de la téléopération et la validation de politique sans nécessiter de matériel physique.
**Comment ça marche :** Construite sur Isaac Lab 3.0 et Isaac Sim 6.2, la simulation s'exécute en Python 3.12 avec PyTorch 2.11 (CUDA 13.0) et communique via CycloneDDS (même protocole que les robots Unitree physiques via unitree_sdk2). Supporte plusieurs configurations de robot (H2-D, R1-A7-D, R1-7A, G1-D, G1 29-DoF) avec effecteurs optionnels (pinces Dex1, Dex3, LinkerHand O6). Inclut des environnements de tâches pour des scènes de maison, supermarché et usine ; peut s'intégrer avec xr_teleoperate pour la collecte de données basée sur la téléopération. Les modèles URDF sont convertis en USD et mis en cache par Isaac Sim.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les plateformes robots (humanoïde G1, manipulateur mobile R1, base mobile H2-D, diverses mains dextères). Le simulateur cible les robots propriétaires d'Unitree et utilise CycloneDDS, la même pile middleware que celle des robots réels unitree_sdk2.
**Équivalent occidental :** Gazebo (Open Robotics), Drake (Toyota Research Institute), infrastructure LeRobot data/sim (Hugging Face)
**Maturité :** Stable (★ 586, 174 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
