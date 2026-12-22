---
## unitreerobotics/uni_calib
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Simplifier l'étalonnage de caméra (intrinsèque, extrinsèque, main-œil) pour robots Unitree en automatisant la capture d'images, la détection de tableau et le calcul de coefficients dans une interface basée sur navigateur, éliminant les workflows OpenCV manuels et permettant un déploiement en un clic des résultats d'étalonnage sur le robot.
**Comment ça marche :** UNICALIB est un banc de travail basé sur navigateur qui guide les utilisateurs à travers des tâches d'étalonnage de caméra (intrinsèque, extrinsèque, main-œil) avec capture d'images en direct à partir de modèles de robots Unitree supportés (G1_D, G1, R1-A7-D, H2-D via leur protocole natif) ou de dossiers d'images personnalisés. Il supporte les modèles de caméra sténopé et fisheye (Kannala-Brandt KB4), les tableaux damier simples et les tableaux ChArUco, la détection automatique d'immobilité/mise au point/flou lors de la capture, et exporte les coefficients d'étalonnage dans un format copiable sur le robot. L'interface est bilingue (mandarin chinois / anglais) et s'exécute entièrement côté client dans le navigateur.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes et humanoïdes (série Go2, B2, H1, G1) ; UNICALIB est spécifiquement conçu pour étalonner leurs matrices de caméras embarquées via des protocoles de communication robot natifs.
**Équivalent occidental :** Paquet camera_calibration ROS (Open Robotics), Kalibr (Autonomous Systems Lab ETH Zurich)
**Maturité :** Actif (★ 7, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/uni_calib
---
