---
## unitreerobotics/unitree_rl_lab
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Fournit des environnements d'entraînement en apprentissage par renforcement et des outils de déploiement sim-to-real pour les robots humanoïdes et quadrupèdes Unitree (Go2, H1, G1). Relie la simulation IsaacLab au contrôle du robot réel via la communication DDS unitree_sdk2.
**Comment ça marche :** Construit sur IsaacLab (framework de simulation physique et RL d'NVIDIA) pour l'entraînement de politiques en simulation. Inclut des environnements Python pour les robots Go2, H1 et G1-29dof. Sim2Sim utilise le moteur physique MuJoCo via unitree_mujoco. Sim2Real déploie les politiques entraînées via des contrôleurs de robot C++ compilés contre unitree_sdk2, communiquant avec le firmware embarqué du robot via DDS et Ethernet. Nécessite un environnement conda avec Isaac Lab et Python installés.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique les robots humanoïdes Go2, H1 et G1 qui utilisent leur unitree_sdk2 propriétaire basé sur DDS pour la communication du firmware, ce qui distingue cette solution des SDK de robots occidentaux qui s'appuient généralement sur ROS ou des middlewares propriétaires.
**Équivalent occidental :** SDK Boston Dynamics (Boston Dynamics), Apprentissage par démonstration (LfD) dans Gazebo (Open Robotics), exemples RL Isaac Sim (NVIDIA)
**Maturité :** Stable (★ 1508, 361 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_lab
---
