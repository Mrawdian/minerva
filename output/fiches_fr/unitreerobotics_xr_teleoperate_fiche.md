---
## unitreerobotics/xr_teleoperate
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 78/100
**Problème résolu :** Activer le pilotage à distance des robots humanoïdes Unitree (H1, G1, H2, R1) via des casques XR (Apple Vision Pro, Meta Quest, PICO) par suivi de la main ou entrée contrôleur, avec streaming vidéo en temps réel et retargeting de la main vers les effecteurs compatibles.
**Comment ça marche :** Application Python construite sur unitree_sdk2_python (communication basée sur DDS avec les robots Unitree sur le réseau), pinocchio pour la cinématique inverse, dex-retargeting pour le mappage de la pose de la main aux commandes d'effecteur, et deux sous-modules personnalisés : teleimager (streaming vidéo JPEG sur ZeroMQ) et televuer (lien Vuer basé sur WebSocket/HTTPS/WebRTC vers les casques XR). Supporte Ubuntu 20.04+ avec conda pour la gestion de l'environnement ; la communication avec le robot est agnostique au matériel (standard DDS) mais limitée aux humanoïdes Unitree et mains compatibles (Dex1-1, Dex3-1, BrainCo, Inspire RH56).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) développe les robots humanoïdes H1, G1, H2, R1 et les mains dextres Dex1/Dex3 que ce système de téléopération cible ; le projet utilise le protocole propriétaire teleimager d'Unitree et la pile DDS unitree_sdk2_python.
**Équivalent occidental :** Aucun — il s'appuie sur OpenTeleVision (UC San Diego) et l'adapte aux humanoïdes Unitree
**Maturité :** Stable (★ 1763, 372 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/xr_teleoperate
---
