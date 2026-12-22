---
## unitreerobotics/unitree_sdk2_python
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir une interface Python pour Unitree SDK2, permettant le contrôle et la surveillance de l'état des robots quadrupèdes et humanoïdes Unitree (Go2, B2, H1, G1) sur le middleware CycloneDDS. Abstrait la communication DDS et les APIs moteur/IMU/capteur pour le contrôle de robot haut niveau et bas niveau.
**Comment ça marche :** Enveloppe Python 3.8+ autour d'Unitree SDK2 utilisant CycloneDDS (Eclipse, version 0.10.2) comme middleware publication-abonnement sous-jacent pour la communication robotique. Le package fournit des APIs haut niveau (modes de locomotion : statique, contrôle de vélocité, contrôle d'attitude, suivi de trajectoire) et le contrôle moteur bas niveau (gains PD articulaires, sortie de couple). OpenCV est utilisé pour l'acquisition d'images de la caméra frontale. L'installation peut se lier contre une CycloneDDS précompilée ou construire à partir des sources ; les exemples démontrent les motifs publication-abonnement, les requêtes d'état et les commandes moteur via l'interface Ethernet.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les robots quadrupèdes et humanoïdes (Go2, B2, H1, G1) et leurs propres actionneurs ; ce SDK est l'interface de contrôle principale pour leurs robots de génération actuelle, qui communiquent exclusivement via CycloneDDS sur Ethernet.
**Équivalent occidental :** Bibliothèque client Python ROS 2 (Open Robotics), Spot SDK (Boston Dynamics)
**Maturité :** Stable (★ 869, 357 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_python
---
