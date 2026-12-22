---
## unitreerobotics/unitree_sdk2_python
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir une interface Python pour le SDK2 de Unitree permettant de contrôler et surveiller des robots quadrupèdes et humanoïdes (Go2, B2, H1, G1) via la messagerie DDS (CycloneDDS). Active les commandes de mouvement haut niveau (station debout, marche, contrôle d'attitude, suivi de trajectoire) et le contrôle moteur bas niveau (position/couple articulaire) sur Ethernet.
**Comment ça marche :** Wrapper Python 3.8+ autour de unitree_sdk2 utilisant CycloneDDS 0.10.2 comme middleware pour la communication du robot. Le SDK expose des API de contrôle haut niveau (mode sport, contrôle de vélocité/attitude/trajectoire, mouvements spéciaux) et des interfaces bas niveau de statut/moteur (retour articulaire, IMU, état batterie, commandes de couple). Les utilisateurs définissent des types de messages DDS personnalisés en Python et communiquent avec les robots Unitree via leur interface réseau. OpenCV est inclus pour le streaming de la caméra frontale.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go2, B2, A1, Go1, B1) et humanoïdes (H1, G1) ; ce SDK sont les liaisons Python officielles pour la génération actuelle de robots (Go2, B2, H1, G1) qui utilisent la pile de protocoles unitree_sdk2 basée sur DDS.
**Équivalent occidental :** SDK Boston Dynamics (Boston Dynamics), API Python HEBI Robotics (HEBI Robotics)
**Maturité :** Stable (★ 869, 357 forks, mis à jour 2026-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_python
---
