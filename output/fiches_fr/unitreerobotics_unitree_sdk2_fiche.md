---
## unitreerobotics/unitree_sdk2
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir un SDK C++ unifié pour communiquer avec et contrôler les robots quadrupèdes et humanoïdes Unitree (Go2, B2, H1, G1, etc.) via DDS, en remplaçant les protocoles de communication spécifiques par robot et en permettant la télédirection multi-robot coordonnée et les comportements autonomes.
**Comment ça marche :** Le SDK est une bibliothèque C++ construite avec CMake ciblant Linux (Ubuntu 20.04 LTS) sur processeurs aarch64 et x86_64. Il dépend de CycloneDDS pour l'intergiciel, Eigen3 pour les mathématiques, Boost pour les utilitaires, libyaml-cpp pour la configuration et libfmt pour le formatage. Les applications se lient à la bibliothèque SDK installée et instancient des objets robot pour envoyer des commandes et recevoir l'état sur les sujets DDS. Les exemples démontrent le contrôle moteur, la télémétrie IMU et les API de locomotion haut niveau.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit des robots quadrupèdes (Go2, B2, A1, Go1, B1) et des humanoïdes (H1, G1) dotés d'actionneurs intégrés et de modules de perception. Ce SDK est leur interface principale pour le contrôle autonome des robots de génération actuelle.
**Équivalent occidental :** ROS 2 (Open Robotics), Isaac SDK (NVIDIA), LeRobot framework (Hugging Face)
**Maturité :** Stable (★ 1501, 409 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2
---
