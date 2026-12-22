---
## unitreerobotics/televuer
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 74/100
**Problème résolu :** Activer la téléopération des robots quadrupèdes et humanoïdes Unitree à partir de casques XR (Apple Vision Pro, Meta Quest 3, Pico 4 Ultra) en reliant le suivi des mains/contrôleurs et les flux vidéo entre l'appareil VR et le robot via une interface de streaming WebSocket/WebRTC.
**Comment ça marche :** TeleVuer est un wrapper Python autour de la bibliothèque Vuer (framework d'interface utilisateur VR open-source) qui expose la pose des mains, l'état des contrôleurs et le suivi de la tête à partir d'appareils XR. Il supporte trois modes d'affichage (immersif, pass-through, ego) et transmet le flux vidéo du robot via ZMQ ou WebRTC au casque. La bibliothèque s'intègre avec le framework xr_teleoperate et fonctionne aux côtés de teleimager pour l'entrée d'image ; elle communique avec les robots Unitree (Go2, B2, H1, G1) en utilisant les SDKs robot standard (unitree_sdk2 sur DDS pour les modèles plus récents, unitree_legged_sdk sur UDP pour les modèles plus anciens).
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes (Go2, B2, A1, Go1) et des humanoïdes (H1, G1) pour la recherche et le déploiement commercial en Chine et à l'international ; cette bibliothèque est la couche d'interface XR pour la téléopération de ces plates-formes propriétaires.
**Équivalent occidental :** Vuer (Vuer-AI, le projet en amont), Isaac Teleop (NVIDIA), ROS 2 Bridge (Open Robotics) — aucun ne fournit la même abstraction de téléopération avec suivi des mains XR-vers-robot pour les plates-formes robot occidentales (Open Robotics)
**Maturité :** Expérimental (★ 53, 51 forks, mis à jour 2026-05)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/televuer
---
