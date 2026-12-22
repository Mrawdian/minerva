---
## unitreerobotics/unitree_sdk2_rs
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 51/100
**Problème résolu :** Fournir des liaisons de langage Rust pour la bibliothèque C++ du SDK2 Unitree, permettant aux développeurs Rust d'écrire des logiciels de contrôle pour les robots Unitree (Go2, B2, H1, G1) en utilisant les mêmes types de messages DDS et mécanismes RPC que le SDK C++ officiel.
**Comment ça marche :** La crate encapsule unitree_sdk2 (le SDK C++ officiel) via un pont cxx pour exposer les API Rust pour les types de messages DDS, la publication/souscription et les appels RPC. Les types de messages sont générés par code à partir de fichiers .msg et utilisent le format de fil CDR pour l'interopérabilité avec d'autres programmes unitree_sdk2. La compilation récupère les bibliothèques unitree_sdk2 précompilées ; elle peut utiliser un chemin SDK local, une URL git personnalisée, ou cloner à partir de GitHub par défaut. Aucun drapeau de fonctionnalité ; toutes les fonctionnalités sont activées par défaut.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est un fournisseur de robotique chinois qui fabrique des quadrupèdes (Go2, B2, A1, Go1, B1) et des humanoïdes (H1, G1) programmés via unitree_sdk2 sur DDS. Cette liaison Rust cible les robots de génération actuelle d'Unitree et maintient la compatibilité du format de fil avec leur écosystème C++.
**Équivalent occidental :** legged_gym (ETH Zurich) pour l'entraînement (ETH Zurich), Isaac Gym (NVIDIA) pour la simulation de robots à pattes ; pour les SDK de robots généraux : ROS (NVIDIA), Drake (MIT), Webots (Cyberbotics)
**Maturité :** Actif (★ 6, 2 forks, mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_rs
---
