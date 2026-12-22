---
## unitreerobotics/uni_calib
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Simplifier l'étalonnage multi-caméras (intrinsèque, extrinsèque, main-œil) pour robots Unitree via un établi basé sur navigateur qui automatise la capture d'images, exécute des algorithmes d'étalonnage et déploie les résultats sur le robot en un clic.
**Comment ça marche :** UNICALIB est un outil basé sur navigateur écrit en TypeScript/JavaScript (frontend) qui communique avec les robots Unitree via leur SDK pour capturer les flux vidéo en direct. Il prend en charge l'étalonnage intrinsèque (Pinhole avec distorsion radiale/tangentielle, Fisheye Kannala-Brandt KB4), l'étalonnage extrinsèque pour les têtes stéréoscopiques et l'étalonnage main-œil (modes œil-en-main et œil-vers-main). L'étalonnage utilise la détection de damier ou de marqueurs ChArUco ; les résultats sont calculés côté serveur (probablement basé sur OpenCV, bien que non explicitement énoncé) et copiés sur les robots exécutant unitree_sdk2 (G1_D, H2-D, Go2, B2) ou unitree_legged_sdk (ancien Go1/A1/B1). La vérification de la mise au point et la validation des paramètres de plateau fournissent des contrôles de qualité pendant la capture.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) est le fournisseur ; cet outil est construit spécifiquement pour l'étalonnage des caméras sur les robots quadrupèdes (Go2, B2, A1, Go1, B1) et humanoïdes (H1, G1, H2-D) d'Unitree qui communiquent via unitree_sdk2 (basé sur DDS) ou unitree_legged_sdk (basé sur UDP) open-source.
**Équivalent occidental :** Kalibr, Basler pylon Camera Software Suite et ROS 2 camera_calibration package (Open Robotics) — bien que UNICALIB soit intégré de bout en bout avec une plateforme robot spécifique plutôt qu'une suite d'étalonnage à usage général
**Maturité :** Actif (★ 7, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/uni_calib
---
