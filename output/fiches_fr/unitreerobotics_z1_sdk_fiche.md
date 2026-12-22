---
## unitreerobotics/z1_sdk
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 60/100
**Problème résolu :** Fournit des API C++ et Python pour contrôler le bras robotique Z1 (bras collaboratif d'Unitree), gérant la cinématique, la planification de trajectoires, la cinématique inverse, et le contrôle de mouvement en temps réel via communication UDP avec le contrôleur embarqué du bras.
**Comment ça marche :** Le SDK expose des classes C++ pour le contrôle du bras (modes position, vitesse, couple), des solveurs de cinématique inverse, et la génération de trajectoires. Des liaisons Python sont fournies via un encapsulage ctypes de la bibliothèque C++. La communication utilise UDP vers le contrôleur du bras Z1. La base de code inclut des exemples pour la prise et dépôt, la téléopération, et la planification de mouvement. Aucun MCU/SoC ou RTOS spécifique n'est nommé dans le README ; le SDK cible le contrôleur hôte communiquant avec le bras.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique le bras Z1 et ses actionneurs ; ce SDK est leur interface de contrôle officielle pour la gamme de produits bras Z1.
**Équivalent occidental :** MoveIt (PickNik Robotics), Universal Robots SDK (Universal Robots), Staubli VAL3 SDK (Stäubli)
**Maturité :** Expérimental (★ 48, 43 forks, mis à jour 2025-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/z1_sdk
---
