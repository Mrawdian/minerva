---
## unitreerobotics/D2-Arm
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 62/100
**Problème résolu :** Fournir un SDK Python et une intégration ROS pour contrôler le bras robotique D2, ainsi qu'une interface de contrôle web (ArmEcho) qui abstrait les protocoles de communication UDP et série USB.
**Comment ça marche :** Le package comprend quatre composants : (1) ArmEcho, une interface web conteneurisée (images Docker x86_64 et aarch64, accessible via le port 8000) qui configure et surveille le bras ; (2) un SDK Python distribué sous forme de wheels manylinux2014 (ABI cp310-abi3, Python 3.10–3.12) qui enveloppe les primitives de mouvement (cibles articulaires/cartésiennes, contrôle servo en temps réel, identification de charge utile) ; (3) un package catkin ROS standard (D2_URDF) avec modèle URDF, maillages et fichiers de lancement pour la simulation et les outils de planification ; (4) la documentation API et 13 scripts d'exemple démontrant la connexion (UDP 192.168.123.2:2000 ou série USB), l'activation/désactivation, les modes de mouvement (movej, servoj, teach/playback), le contrôle de pince et la mise à jour du microprogramme. La communication utilise par défaut UDP ; la série USB (pyserial) est optionnelle. Aucun détail de chipset n'est exposé dans le package de livraison.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) est le fabricant du bras D2 ; il s'agit d'un kit de livraison officiel pour l'un de ses produits. Le SDK et le modèle ROS suivent les conventions open-source standard et ne ciblent pas les puces, clouds ou protocoles spécifiques à la Chine.
**Équivalent occidental :** Panda Research Robot SDK, UR+ Ecosystem, KUKA iiQKA SDK
**Maturité :** Actif (★ 1, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/D2-Arm
---
