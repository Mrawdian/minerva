---
## unitreerobotics/unitree_sdk2
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 66/100
**Problème résolu :** Fournit un SDK C++ pour communiquer avec les robots quadrupèdes Unitree (séries Go1, Go2, B1, H1) sur matériel hétérogène (aarch64 et x86_64), en abstrayant les interfaces de contrôle de locomotion bas niveau, de télémétrie d'état et de fusion de capteurs.
**Comment ça marche :** Écrit en C++ avec système de compilation basé sur CMake ciblant Ubuntu 20.04 LTS (GCC 9.4.0). Les dépendances principales incluent Eigen3 (algèbre linéaire), libyaml-cpp (configuration), Boost (utilitaires) et libfmt (formatage de chaîne). Fournit des interfaces de bibliothèque header-only et compilées pour les commandes de mouvement du robot, la rétroaction de l'état IMU/articulation et les protocoles de communication sans fil. Les exemples démontrent l'intégration via le modèle find_package() de CMake.
**Spécificité chinoise :** Développé par Unitree Robotics, une entreprise chinoise de robotique quadrupède. Le SDK cible les robots Unitree propriétaires (Go1, Go2, B1, H1) qui utilisent des contrôleurs de mouvement personnalisés ; aucune dépendance documentée vis-à-vis du fournisseur de chipset (HiSilicon, Rockchip, Espressif). Aucune intégration WeChat/Alipay/Baidu Cloud notée.
**Équivalent occidental :** Boston Dynamics Spot SDK, ANYmal API (ANYbotics), pile middleware Clearpath Robotics — bibliothèques de mouvement de robot spécifiques au domaine plutôt qu'équivalents à usage général.
**Maturité :** Stable (★ 1501, 409 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2
---
