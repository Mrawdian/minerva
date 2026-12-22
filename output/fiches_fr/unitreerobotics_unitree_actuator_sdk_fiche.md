---
## unitreerobotics/unitree_actuator_sdk
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 62/100
**Problème résolu :** Fournir un SDK C++ et Python pour commander les actionneurs Unitree (moteurs GO-M8010-6, A1, B1) via une communication série, en abstrayant les paramètres de contrôle moteur (rigidité, amortissement, couple) et en gérant la conversion de coordonnées du côté rotor vers le côté sortie.
**Comment ça marche :** Le SDK est une fine couche de communication série écrite en C++ et Python qui encapsule les structures de commande/données moteur. Les utilisateurs instancient un port série, remplissent une struct de commande avec le type de moteur, les gains PID (kp, kd), la position/vitesse/couple désirée, et appellent sendRecv() pour interroger l'état du moteur. La bibliothèque gère la distinction entre les paramètres de contrôle du côté rotor et du côté sortie et fournit des formules de conversion ; le type de moteur détermine le ratio de réduction et le mode de contrôle (FOC). Compilation avec CMake (gcc ≥5.4 pour x86, ≥7.5 pour ARM).
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go1, Go2, A1, B1, B2, H1, G1) et leurs actionneurs intégrés ; ce SDK est l'interface de contrôle de la gamme de moteurs propriétaires d'Unitree utilisée sur l'ensemble de la plateforme robotique.
**Équivalent occidental :** Pico SDK (Raspberry Pi), nRF Connect SDK (Nordic Semiconductor)
**Maturité :** Expérimental (★ 153, 48 forks, mis à jour 2025-01)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_actuator_sdk
---
