---
## unitreerobotics/unitree_mujoco
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 68/100
**Problème résolu :** Permettre l'intégration transparente des programmes de contrôle Unitree SDK2 (variantes C++ et Python) dans un simulateur basé sur MuJoCo pour la vérification sim-to-real des contrôleurs moteur, sans réécriture du code applicatif.
**Comment ça marche :** Le simulateur encapsule Unitree SDK2 et SDK2-Python pour intercepter les commandes moteur bas niveau (LowCmd, LowState) et les données IMU, les transmettant au moteur physique de MuJoCo. Deux implémentations parallèles existent : C++ (recommandé, utilisant l'interface DDS Unitree SDK2 et l'API C++ MuJoCo) et Python (utilisant les liaisons SDK2-Python). Les robots supportés incluent Go2, B2, H1, G1 et AS2 ; chacun possède un fichier modèle MJCF XML. Les dépendances incluent libspdlog, Boost, GLFW3 et MuJoCo 3.3.6+.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est le fabricant des quadrupèdes et humanoides Go2, B2, H1, G1. Le simulateur s'interface directement avec le protocole de messagerie DDS SDK2 propriétaire d'Unitree et l'abstraction de contrôle moteur, ce qui le rend spécifique à l'écosystème matériel d'Unitree.
**Équivalent occidental :** Isaac Sim avec plug-in URDF/MuJoCo de robot personnalisé (NVIDIA), Gazebo + ros2_control (Open Robotics), Drake (MIT)
**Maturité :** Stable (★ 1352, 450 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_mujoco
---
