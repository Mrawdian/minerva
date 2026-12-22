---
## unitreerobotics/xr_teleoperate
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 78/100
**Problème résolu :** Activer la téléopération à distance de robots humanoïdes Unitree (H1, G1, H2, R1) à l'aide de casques XR (Apple Vision Pro, Meta Quest, PICO) comme interface d'entrée, transmettant la capture de mouvement de l'opérateur et recevant un retour vidéo en première personne via le réseau.
**Comment ça marche :** Application Python construite sur unitree_sdk2_python (couche de communication basée sur DDS pour robots Unitree) et deux sous-modules Unitree : teleimager (streaming vidéo sur ZMQ, codé en JPEG) et televuer (front-end WebRTC/HTTPS pour clients XR). Nécessite pinocchio (cinématique), numpy et libjpeg-turbo (décodage JPEG). S'exécute sur Ubuntu 20.04/22.04 ; testé avec des environnements conda. Intégré à Isaac Lab pour la simulation de robots Unitree et de mains dextères (Dex1, Dex3).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique les robots humanoïdes H1, G1, H2, R1 et fournit unitree_sdk2_python en open-source ; ce référentiel démontre la téléopération sur les plates-formes humanoïdes propres d'Unitree via leur intergiciel robotique basé sur DDS.
**Équivalent occidental :** Exemples de téléopération MuJoCo (Google DeepMind), SDK de téléopération Spot (Boston Dynamics), code de démonstration LeRobot/ALOHA (Hugging Face / Stanford) ; à noter que peu de solutions de téléopération open-source ciblent les robots humanoïdes commerciaux
**Maturité :** Stable (★ 1763, 372 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/xr_teleoperate
---
