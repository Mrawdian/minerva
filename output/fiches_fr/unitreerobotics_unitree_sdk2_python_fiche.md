---
## unitreerobotics/unitree_sdk2_python
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 66/100
**Problème résolu :** Fournit une liaison Python pour Unitree SDK2, permettant le contrôle moteur de haut et bas niveau, la télémétrie d'état et l'accès aux capteurs sur les robots quadrupèdes Unitree (p. ex., Go1, Go2) sans nécessiter de développement en C++.
**Comment ça marche :** Wrapper Python 3.8+ autour d'Unitree SDK2 utilisant Eclipse CycloneDDS (0.10.2) comme intergiciel pour la communication inter-processus basée sur DDS. Expose des API de haut niveau (stand, walk, contrôle d'attitude, suivi de trajectoire) et des commandes moteur de bas niveau (contrôle PD des articulations avec gains kp/kd configurables). Les dépendances incluent numpy et opencv-python. La communication réseau s'effectue via Ethernet vers le robot via le nom d'interface spécifié (p. ex., enp2s0).
**Spécificité chinoise :** Hébergé sur GitHub par unitreerobotics (Unitree Robotics, un fournisseur chinois de robotique quadrupède). Aucune puce informatique particulière, norme ou écosystème chinois au-delà de l'origine géographique de l'auteur.
**Équivalent occidental :** Bibliothèques client ROS2 Python, Boston Dynamics Spot SDK (Python), Ghost Robotics SDK
**Maturité :** Stable (★ 869, 357 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_python
---
