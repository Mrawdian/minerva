---
## unitreerobotics/z1_sdk
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 60/100
**Problème résolu :** Fournir un SDK logiciel pour contrôler le bras robotique Z1 de Unitree, incluant les protocoles de communication bas niveau, la cinématique et les interfaces de contrôle de mouvement pour les applications C++ et Python.
**Comment ça marche :** Le SDK Z1 est un framework de communication avec le bras Z1 sur un protocole réseau (probablement basé sur DDS, cohérent avec l'architecture robot plus récente de Unitree). Il expose des APIs pour le contrôle articulaire, le positionnement de l'effecteur terminal et la rétroaction des capteurs. Le SDK est écrit en C++ avec des liaisons Python. La cible matérielle est le bras Z1 lui-même, qui exécute la pile de contrôle de Unitree sur un module de calcul Linux embarqué.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique le bras robotique Z1 et d'autres robots à pattes et humanoïdes ; ce SDK est l'interface de contrôle officielle de Unitree, s'intégrant avec leurs protocoles d'actionneurs propriétaires et leur architecture de contrôle distribué utilisés dans toute leur gamme de robots.
**Équivalent occidental :** ROS 2 (Open Robotics), SDK Universal Robots+ (Universal Robots), Interface de Contrôle Franka (Franka Emika)
**Maturité :** Expérimental (★ 48, 43 forks, mis à jour 2025-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/z1_sdk
---
