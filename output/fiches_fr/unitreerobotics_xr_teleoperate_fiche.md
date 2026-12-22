---
## unitreerobotics/xr_teleoperate
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 78/100
**Problème résolu :** Activer la téléopération à distance de robots humanoïdes Unitree (H1, G1, H2, R1) à partir de dispositifs XR (Apple Vision Pro, Meta Quest 3, PICO 4 Ultra Enterprise) sur réseau, traduisant la pose de la tête et l'entrée du contrôleur manuel en commandes articulaires du robot.
**Comment ça marche :** Application Python construite sur unitree_sdk2_python (qui utilise DDS/CycloneDDS pour la communication avec le robot), pinocchio pour la cinématique inverse, et deux sous-modules personnalisés : teleimager (diffusion vidéo sur ZMQ utilisant PyTurboJPEG) et televuer (frontal WebRTC/HTTPS pour dispositifs XR). S'exécute sur PC Ubuntu 20.04/22.04 ; testé avec environnement conda épinglant pinocchio 3.1.0 et numpy 1.26.4. Intègre l'entrée du contrôleur manuel BrainCo aux côtés du suivi de dispositif XR standard.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique les robots humanoïdes H1, G1, H2 et R1 que ce dépôt téléopère ; le projet étend le unitree_sdk2_python propriétaire d'Unitree aux flux d'entrée XR.
**Équivalent occidental :** Boston Dynamics Spot SDK (Boston Dynamics), Open Teleoperations Project (OpenTeleVision), Shadow Robot Teleoperation Suite (Shadow Robot Company)
**Maturité :** Stable (★ 1763, 372 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/xr_teleoperate
---
