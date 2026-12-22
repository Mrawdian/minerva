---
## unitreerobotics/dfx_inspire_service
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Fournit une interface de contrôleur C++ pour la main dextère RH56 d'Unitree (fabriquée par Inspire Robots), permettant la commande moteur au niveau des articulations et la télémétrie d'état sur communication série/DDS pour l'intégration avec les humanoïdes Unitree H1 et G1.
**Comment ça marche :** Le contrôleur s'exécute en tant que service qui communique par série (RS-232/USB) avec le microcontrôleur de la main et expose une interface de sujet DDS (`rt/inspire/cmd` pour les commandes, `rt/inspire/state` pour la rétroaction d'état). Écrit en C++, il dépend de libboost, libspdlog et unitree_sdk2 (qui fournissent les liaisons DDS/CycloneDDS et les types de messages MotorCmds_/MotorStates_). L'application exemple démontre la commande de 12 moteurs (les deux mains) via des tableaux IDL. Se compile avec CMake sur Linux (ARM64 ou x86 en tant qu'hôte) ; s'exécute sur les robots H1/G1.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique les robots humanoïdes H1 et G1 qui utilisent ce contrôleur de main. La main RH56 elle-même est fabriquée par Inspire Robots (une entreprise distincte), mais Unitree l'intègre dans sa plateforme humanoïde via le middleware DDS unitree_sdk2.
**Équivalent occidental :** API de commande moteur Shadow Hand, SDK de pince Universal Robots (Universal Robots)
**Maturité :** Expérimental (★ 57, 23 forks, mis à jour 2025-09)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/dfx_inspire_service
---
