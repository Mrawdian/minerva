---
## unitreerobotics/xr_teleoperate
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 78/100
**Problème résolu :** Activer la téléopération des robots humanoïdes Unitree (H1, G1, H2, R1) à partir de casques XR (Apple Vision Pro, Meta Quest, PICO) en utilisant le suivi des mains et du corps pour une téléopération naturelle sans entrée manuelle de joystick.
**Comment ça marche :** Application Python construite sur unitree_sdk2_python (communication basée sur DDS avec les robots Unitree), intégrant la pile OpenTeleVision/TeleVision pour le streaming vidéo XR (via PyTurboJPEG), dex-retargeting pour la correspondance des poses des mains avec les effecteurs dextères (mains Unitree Dex1/Dex3, BrainCo, Inspire), et HTTPS/WebRTC pour la connectivité sécurisée du casque. S'exécute sur Ubuntu 20.04/22.04 ; utilise Pinocchio pour la cinématique, conda pour la gestion des dépendances (Python 3.10, numpy 1.26.4).
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe les robots humanoïdes cibles (H1, G1, H2, R1) et les mains dextères (Dex1-1, Dex3-1) ; ce dépôt fournit le logiciel de téléopération de référence pour les robots annoncés publiquement par Unitree, intégrant leurs protocoles de contrôle des mains propriétaires.
**Équivalent occidental :** Aucun — il s'appuie sur OpenTeleVision (UC San Diego) et l'adapte aux humanoïdes Unitree
**Maturité :** Stable (★ 1763, 372 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/xr_teleoperate
---
