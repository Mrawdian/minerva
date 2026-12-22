---
## unitreerobotics/uni_calib
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Rationalisez l'étalonnage intrinsèque, extrinsèque et main-caméra pour les robots Unitree via un établi basé sur un navigateur qui automatise la capture d'images, exécute les algorithmes d'étalonnage et déploie les résultats directement sur le robot sans transfert de fichier manuel.
**Comment ça marche :** UNICALIB est une application web (interface graphique basée sur un navigateur) pour l'étalonnage multi-étapes de caméra. Elle prend en charge l'étalonnage intrinsèque (modèles Pinhole et Fisheye KB) en utilisant des plateaux d'échiquier ordinaires ou ChArUco ; l'étalonnage extrinsèque pour les paires de têtes stéréo ; et l'étalonnage main-caméra (modes eye-in-hand et eye-to-hand) pour les quadrupèdes et humanoïdes Unitree. La capture en direct s'intègre aux robots Unitree (Go2, B2, H1, G1, etc.) via leur middleware DDS ; l'étalonnage personnalisé accepte également des dossiers d'images pré-enregistrées. Le résultat inclut des vues de validation 3D et un déploiement en un clic sur le robot. Le moteur d'étalonnage principal utilise les algorithmes OpenCV (intrinsèque : coefficients de distorsion standard k1, k2, p1, p2, k3 ; extrinsèque : géométrie multi-vue). Langue bilingue chinois/anglais.
**Spécificité chinoise :** Construit et maintenu par Unitree Robotics (Hangzhou), un fabricant leader chinois de robots quadrupèdes et humanoïdes. L'outil est étroitement intégré à la gamme de robots actuelle d'Unitree (Go2, B2, H1, G1, R1-A7-D, H2-D) et leur pile de communication unitree_sdk2 basée sur DDS.
**Équivalent occidental :** Package camera_calibration ROS 2 (Open Robotics), Kalibr (ETH Zurich, suite d'étalonnage multi-caméra + IMU)
**Maturité :** Actif (★ 7, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/uni_calib
---
