---
## unitreerobotics/televuer
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 74/100
**Problème résolu :** Activer la téléopération immersive des robots quadrupèdes et humanoïdes Unitree à l'aide de dispositifs XR (Apple Vision Pro, Meta Quest 3, Pico 4) avec suivi des mains et des contrôleurs, en intégrant la diffusion vidéo et les retours d'état du mouvement dans une interface XR unique.
**Comment ça marche :** TeleVuer encapsule la bibliothèque Vuer (un framework de visualisation XR basé sur le web) pour gérer la téléopération des robots Unitree. Il prend en charge plusieurs modes d'affichage (immersif, pass-through, ego) pour des vues en première personne ou de réalité augmentée, diffuse le flux vidéo du robot via ZMQ ou WebRTC, reçoit la pose et l'état des mains/contrôleurs du dispositif XR, et échange les commandes de mouvement avec le robot via le protocole Unitree. Écrit en Python avec des dépendances sur Vuer, OpenSSL pour la génération de certificats et des bibliothèques WebRTC optionnelles. Cible les plates-formes XR avec des interfaces basées sur le web plutôt que du matériel MCU/SoC spécifique.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go1, Go2, B1, B2) et des humanoïdes (H1, G1) qui utilisent une communication basée sur DDS (via unitree_sdk2) ou des piles héritées UDP ; TeleVuer s'intègre de manière transparente à la pile de contrôle des robots Unitree pour permettre la téléopération XR de ces plates-formes.
**Équivalent occidental :** Spot SDK (Boston Dynamics), Robot Operating System 2 / rclpy (Open Robotics), Isaac Sim (NVIDIA) — bien qu'aucune bibliothèque occidentale unique ne parallélise directement l'abstraction de téléopération XR-first de TeleVuer pour les robots d'un fournisseur spécifique.
**Maturité :** Expérimental (★ 53, 51 forks, mis à jour 2026-05)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/televuer
---
