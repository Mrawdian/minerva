---
## unitreerobotics/dfx_inspire_service
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Fournit un contrôleur middleware pour la main dextère RH56DFX d'Unitree (12 moteurs par main) sur les robots humanoïdes H1 et G1, traduisant les messages de commande moteur de haut niveau en contrôle matériel basé sur série via l'interface DDS du unitree_sdk2.
**Comment ça marche :** Application C++ construite sur unitree_sdk2 (qui utilise CycloneDDS pour la transmission de messages) et communique avec la main dextère via série (USB/UART). Accepte les messages MotorCmds_ sur le sujet rt/inspire/cmd et publie l'état MotorStates_ sur le sujet rt/inspire/state. Dépendances : libboost, libspdlog. Supporte les robots humanoïdes Unitree H1 et G1 avec des chemins de construction séparés pour chaque plateforme.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les robots humanoïdes H1 et G1 qui intègrent ce contrôleur ; la main fait partie de l'écosystème d'actionneurs intégré d'Unitree et communique via CycloneDDS, le middleware standard dans l'architecture actuelle du SDK2 des robots Unitree.
**Équivalent occidental :** Pile de contrôle ROS2 (Open Robotics), MoveIt (PickNik Robotics)
**Maturité :** Expérimental (★ 57, 23 forks, mis à jour 2025-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/dfx_inspire_service
---
