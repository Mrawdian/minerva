---
## unitreerobotics/unitree_actuator_sdk
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 62/100
**Problème résolu :** Fournit un SDK C++ et Python pour communiquer avec et piloter les actionneurs Unitree (moteurs GO-M8010-6, A1, B1) via protocole série. Abstrait les structures de commande moteur, les conversions de rapport de réduction et les paramètres du mode FOC pour simplifier l'intégration dans les applications robotiques.
**Comment ça marche :** Le SDK offre une couche de communication série (sendRecv) pour l'échange bidirectionnel de commandes moteur et de télémétrie. Les types de moteurs et les modes de commande sont énumérés ; les exemples démontrent les conversions de repère rotor par rapport au repère en sortie et la mise à l'échelle des gains PD selon le rapport de réduction. Construit avec CMake ; supporte les plateformes x86 (gcc ≥5.4.0) et ARM (gcc ≥7.5.0). Inclut les liaisons C++ et Python pour les structures de commande/données.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go1, Go2, A1, B1, B2, H1, G1) et sa propre gamme d'actionneurs ; ce SDK pilote les moteurs de marque Unitree intégrés à ces plateformes.
**Équivalent occidental :** SDK Boston Dynamics (Boston Dynamics), SDK Ghost Robotics (Ghost Robotics), ROS Open Robotics (Open Robotics)
**Maturité :** Expérimental (★ 153, 48 forks, mis à jour 2025-01)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_actuator_sdk
---
