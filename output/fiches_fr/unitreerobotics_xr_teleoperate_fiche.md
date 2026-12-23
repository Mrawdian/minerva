---
## unitreerobotics/xr_teleoperate
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 78/100
**Problème résolu :** Activer la téléopération en temps réel des robots humanoïdes Unitree (H1, G1, H2, R1) à partir de casques XR (Apple Vision Pro, Meta Quest, PICO) en utilisant le suivi des mains et des contrôleurs avec retargeting de mains dextres.
**Comment ça marche :** Application Python construite sur unitree_sdk2_python (DDS/CycloneDDS pour la communication robot), module teleimager (streaming d'images basé sur ZeroMQ avec WebRTC optionnel) et module televuer (protocole Vuer sur HTTPS/WebSocket pour la connexion client XR). Le retargeting des mains utilise la bibliothèque dex-retargeting. Supporte le suivi des mains XR ou l'entrée des contrôleurs XR (incluant les commandes de déplacement). Testé sur Ubuntu 20.04/22.04 ; supporte plusieurs mains dextres (Unitree Dex1-1, Dex3-1, BrainCo, Inspire).
**Spécificité chinoise :** Unitree Robotics (Hangzhou) développe des robots humanoïdes (H1, G1, H2, R1) et des mains dextres (Dex1, Dex3) avec actionneurs et capteurs intégrés ; ce référentiel fournit le micrologiciel de téléopération pour la plateforme robot propriétaire d'Unitree via son SDK open-source.
**Équivalent occidental :** Aucun — il s'appuie sur OpenTeleVision (UC San Diego) et l'adapte aux humanoïdes Unitree
**Maturité :** Stable (★ 1763, 372 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/xr_teleoperate
---
