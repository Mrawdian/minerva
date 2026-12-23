---
## unitreerobotics/unitree_sdk2 [MODIFIÉ]
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir une interface de contrôle et de communication unifiée pour les robots quadrupèdes et humanoïdes de génération actuelle d'Unitree (Go2, B2, H1, G1) en utilisant le middleware DDS, remplaçant le legged_sdk basé sur UDP utilisé dans les anciennes plates-formes.
**Comment ça marche :** Le SDK est distribué sous forme de bibliothèques statiques précompilées (x86_64 et aarch64) avec des compilations d'exemples basées sur CMake et des scripts d'installation. Il encapsule CycloneDDS 0.10.2 (précompilé dans thirdparty/) comme épine dorsale de communication entre les contrôleurs hôtes et les robots. Les exemples sont écrits en C++ et compilés avec GCC 9.4.0 sur Ubuntu 20.04 LTS ; le projet nécessite CMake ≥3.10, Eigen3, Boost, libyaml-cpp et libfmt comme dépendances d'exécution. Les cibles sont aarch64 (calcul embarqué) et x86_64 (contrôleurs distants).
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique un portefeuille de robots à pattes (quadrupèdes Go2, B2, A1, Go1, B1 et humanoïdes H1, G1) et d'effecteurs terminaux dextéreux ; ce SDK est leur interface de programmation standard actuelle pour les plates-formes Go2, B2, H1 et G1.
**Équivalent occidental :** Spot SDK (Boston Dynamics)
**Maturité :** Stable (★ 1502, 409 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2
---
