---
## unitreerobotics/unitree_mujoco
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Fournit un simulateur basé sur MuJoCo qui expose la même interface de messages DDS (LowCmd, LowState, SportModeState, IMUState) que les robots Unitree physiques, permettant au code de contrôle écrit pour unitree_sdk2, unitree_sdk2_python et unitree_ros2 de s'exécuter inchangé entre la simulation et le matériel sans portage de code.
**Comment ça marche :** Le simulateur est implémenté en deux versions : une variante C++ (recommandée) construite sur unitree_sdk2 et MuJoCo, et une variante Python utilisant unitree_sdk2_python et MuJoCo. Il inclut des fichiers de modèle de robot MJCF pour Go2, B2, H1, G1 et AS2, plus un outil de génération de terrain. La communication s'effectue via DDS (CycloneDDS, une norme ouverte), reflétant les messages de contrôle moteur bas niveau des robots réels (LowCmd pour les commandes, LowState pour le retour d'information). Les dépendances incluent libyaml-cpp, libspdlog, Boost, GLFW3 et MuJoCo 3.3.6.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est un fabricant chinois de robots quadrupèdes et humanoïdes. Le simulateur s'intègre à l'écosystème SDK d'Unitree (unitree_sdk2, unitree_sdk2_python, unitree_ros2) et simule directement les plateformes Unitree (Go2, B2, H1, G1, AS2).
**Équivalent occidental :** Isaac Sim (NVIDIA) avec la pile ROS 2 de NVIDIA (NVIDIA), les liaisons Python MuJoCo (Google DeepMind) associées à un middleware robot générique (Google DeepMind), Gazebo (Open Robotics) avec des plugins robot personnalisés (Open Robotics)
**Maturité :** Stable (★ 1355, 450 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_mujoco
---
