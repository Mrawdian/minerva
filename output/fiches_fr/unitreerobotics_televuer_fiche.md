---
## unitreerobotics/televuer
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 74/100
**Problème résolu :** Activer la téléopération immersive des robots quadrupèdes et humanoïdes Unitree via des casques XR (Apple Vision Pro, Meta Quest 3, Pico 4 Ultra) avec suivi des mains et des contrôleurs pour un contrôle intuitif des robots dans les environnements de réalité étendue.
**Comment ça marche :** TeleVuer est un wrapper Python autour de la bibliothèque Vuer en amont, adapté pour s'intégrer aux robots Unitree. Il gère les flux d'entrée des appareils XR (pose des mains, état du contrôleur) et restitue les flux vidéo des caméras robot (via ZMQ ou WebRTC) au casque XR en trois modes d'affichage : immersif (vue à la première personne du robot), pass-through (vidéo du monde réel provenant des caméras du casque) et ego (hybride). Il fonctionne aux côtés de la bibliothèque teleimager pour le transport d'images et coordonne avec la bibliothèque xr_teleoperate pour les pipelines de téléopération complets.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes (Go1, Go2, B1, B2) et des humanoïdes (H1, G1) que cette bibliothèque permet de contrôler via XR. TeleVuer traduit l'entrée des mains et des contrôleurs des appareils XR commerciaux en protocoles de contrôle propriétaires Unitree.
**Équivalent occidental :** Meta Horizon Workrooms, composants du cadre Immersive Teleoperations dans ROS 2, Isaac Manipulator pour la téléopération
**Maturité :** Expérimental (★ 53, 51 forks, mis à jour 2026-05)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/televuer
---
