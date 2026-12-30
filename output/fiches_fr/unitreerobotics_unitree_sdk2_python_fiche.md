---
## unitreerobotics/unitree_sdk2_python
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournit des liaisons Python pour le SDK2 Unitree, permettant le contrôle de robot haut et bas niveau (locomotion, commandes de couple articulaire, lecture de capteur) et l'entrée de contrôleur sans fil via DDS (CycloneDDS) pour les quadrupèdes et humanoïdes Unitree.
**Comment ça marche :** Enveloppe Python 3.8+ autour d'unitree_sdk2 utilisant CycloneDDS 0.10.2 pour la communication inter-processus. L'API haut niveau abstrait les modes sport (station debout, contrôle de vitesse, suivi de trajectoire) ; l'API bas niveau expose le contrôle moteur direct (consignes d'angle/couple articulaire avec gains Kp/Kd) et la télémétrie IMU/état. Le service de mouvement haut niveau (sport_mode) doit être coupé depuis l'application avant tout contrôle bas niveau, pour éviter des ordres contradictoires. Les exemples démontrent la messagerie pub/sub, le sondage d'état et la gestion d'entrée manette ; les utilisateurs configurent le nom d'interface réseau (Ethernet) en tant qu'argument CLI.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les quadrupèdes et humanoïdes que ce SDK pilote (les exemples couvrent Go2, B2, A2, AS2, H1, H2, G1 et R1 ; les anciens Go1, A1 et B1 utilisent un autre SDK) ; ce dépôt est l'interface Python officielle pour contrôler ces robots via Ethernet DDS.
**Équivalent occidental :** Spot SDK (Boston Dynamics)
**Maturité :** Stable (★ 869, 357 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_python
---
