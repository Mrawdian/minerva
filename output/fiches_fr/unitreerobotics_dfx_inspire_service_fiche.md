---
## unitreerobotics/dfx_inspire_service
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Fournit une interface de contrôleur C++ pour la main dextère RH56 de Unitree (fabriquée par Inspire Robots) via communication série, en abstrayant la messagerie de commande/état des moteurs via des sujets DDS compatibles avec les humanoïdes H1 et G1 de Unitree.
**Comment ça marche :** Le service communique avec la main RH56 via un port série USB, en traduisant les commandes utilisateur du sujet DDS `rt/inspire/cmd` (messages MotorCmds_) en contrôle moteur de bas niveau et en publiant les retours d'état via `rt/inspire/state` (messages MotorStates_). Construit en C++ en utilisant CycloneDDS pour la messagerie, Boost et spdlog pour la journalisation. Prend en charge les plates-formes humanoïdes Unitree H1 et G1 ; le firmware de la main est contrôlé via protocole série avec 12 moteurs (les deux mains combinées). Nécessite unitree_sdk2 (qui inclut les liaisons CycloneDDS) comme dépendance de compilation.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique les humanoïdes H1 et G1 et intègre les mains dextères RH56 (un composant tiers d'Inspire Robots) dans leur plate-forme ; ce contrôleur fait le lien entre l'écosystème SDK basé sur DDS de Unitree et le matériel de la main.
**Équivalent occidental :** Pile de contrôle de main ROS 2 (Open Robotics), SDK NVIDIA Isaac pour la manipulation robotique (NVIDIA)
**Maturité :** Expérimental (★ 57, 23 forks, mis à jour 2025-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/dfx_inspire_service
---
