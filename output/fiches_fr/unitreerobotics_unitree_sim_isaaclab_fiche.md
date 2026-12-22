---
## unitreerobotics/unitree_sim_isaaclab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 71/100
**Problème résolu :** Fournir un environnement de simulation pour les robots humanoïdes et de manipulation mobile Unitree (G1, H2-D, série R1) qui reproduit la communication DDS et les interfaces de contrôle des robots réels, permettant la réutilisation du code entre la simulation et le matériel lors du développement d'algorithmes et de la collecte de données basée sur la téléopération.
**Comment ça marche :** Construit sur NVIDIA Isaac Lab 3.0 et Isaac Sim 6.2, le projet encapsule les robots Unitree (H2-D, R1-A7-D, R1-7A, G1-D, G1 29-DoF) en tant que tâches de simulation avec abonnements/publications de sujets DDS correspondants. Python 3.12, PyTorch 2.11.0 (CUDA 13.0) et CycloneDDS 0.10.x gèrent la communication. Supporte plusieurs effecteurs terminaux (pinces Dex1/Dex2-5/Dex3, LinkerHand) et variantes de scènes (maison, supermarché, usine) ; comprend la lecture de mouvement, la génération de données et des crochets d'intégration pour la téléopération via xr_teleoperate et des frameworks d'apprentissage basés sur les agents.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) produit le matériel cible : plates-formes à base de roues et humanoïdes (G1, série H2-D, R1) et leurs actionneurs personnalisés. Le simulateur utilise CycloneDDS, le même middleware déployé sur les robots Unitree actuels (Go2, B2, H1, G1) pour le contrôle en temps réel.
**Équivalent occidental :** Spot Sim (Boston Dynamics), Gazebo (Open Robotics), PyBullet (Bullet Physics), MuJoCo (DeepMind)
**Maturité :** Stable (★ 586, 174 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
