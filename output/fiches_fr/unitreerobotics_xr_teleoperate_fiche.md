---
## unitreerobotics/xr_teleoperate
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 78/100
**Problème résolu :** Activer la téléopération à distance des robots humanoïdes Unitree (H1, G1, H2, R1) à partir de dispositifs XR (Apple Vision Pro, Meta Quest 3, PICO 4) en reliant la pile de contrôle basée sur DDS du robot aux flux d'entrée XR et aux retours vidéo via WebRTC.
**Comment ça marche :** Application Python qui s'exécute sur un PC associé au casque XR et au robot. Elle utilise unitree_sdk2_python pour communiquer avec le robot via DDS, intègre la bibliothèque teleimager pour la transmission vidéo avec compression PyTurboJPEG, et televuer pour la connectivité WebRTC et HTTPS sécurisée aux clients XR. Pinocchio (3.1.0) gère la cinématique inverse pour le contrôle des bras à partir du suivi des mains XR ; NumPy traite les données des capteurs. Supporte l'entrée du contrôleur de main BrainCo aux côtés du suivi des mains XR natif. Testé sur Ubuntu 20.04 et 22.04.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les robots humanoïdes H1, G1, H2 et R1 ainsi que leurs actionneurs et capteurs intégrés ; ce référentiel est le framework de téléopération officiel d'Unitree pour ces robots.
**Équivalent occidental :** ROS 2 Humble + piles de perception standard (Open Robotics), que de nombreuses institutions de recherche utilisent pour la téléopération humanoïde ; aucun équivalent occidental combine l'entrée de dispositifs XR avec une pile de contrôle humanoïde commerciale en une seule application clé en main
**Maturité :** Stable (★ 1763, 372 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/xr_teleoperate
---
