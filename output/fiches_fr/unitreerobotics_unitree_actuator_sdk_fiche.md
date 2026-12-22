---
## unitreerobotics/unitree_actuator_sdk
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 62/100
**Problème résolu :** Fournit un SDK C++ et Python pour la communication série directe et la commande des moteurs GO-M8010-6, A1 et B1 d'Unitree via UART/USB, avec des exemples pour les commandes de position/vitesse/couple et les transformations de coordonnées côté rotor vers sortie.
**Comment ça marche :** Le SDK est une bibliothèque de pilote série légère écrite en C++ (avec liaisons Python) qui encapsule les structures de commande et de rétroaction du moteur, gère la sérialisation des trames basée sur CRC, et abstrait le protocole pour les actionneurs de quadrupède A1/B1. Il requiert gcc 5.4+ (x86) ou 7.5+ (ARM), se construit via CMake, et s'exécute sur Linux. Les exemples démontrent le contrôle en mode FOC avec des paramètres de raideur/amortissement (kp, kd) et des commandes de vitesse, en tenant compte du facteur de réduction d'engrenage interne entre les arbres du rotor et de la sortie.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go1, Go2, A1, B1, B2, H1, G1) et ses propres actionneurs sans balais ; ce SDK cible les interfaces motrices propriétaires d'Unitree et fait partie de l'écosystème de logiciels de robotique open-source de l'entreprise.
**Équivalent occidental :** Paquets de contrôleur moteur ROS (Open Robotics), pilote de pince/bras PR2 (Willow Garage), SDK Spot de Boston Dynamics (Boston Dynamics)—bien que ce dernier soit propriétaire et fermé ; les solutions plus directement comparables sont les bibliothèques de pilote moteur ouvertes comme ODrive (ODrive Robotics), VESC (Benjamin Vedder)
**Maturité :** Expérimental (★ 153, 48 forks, mis à jour 2025-01)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_actuator_sdk
---
