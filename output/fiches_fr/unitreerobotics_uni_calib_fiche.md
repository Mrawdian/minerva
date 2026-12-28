---
## unitreerobotics/uni_calib [MODIFIÉ]
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Rationalisez l'étalonnage multi-caméras (intrinsèque, extrinsèque, œil-main) pour les robots humanoïdes et quadrupèdes Unitree via un établi basé sur navigateur. Automatisez la détection de plateau, la guidance de mise au point en direct et le déploiement en un clic des résultats d'étalonnage vers le système embarqué du robot.
**Comment ça marche :** UNICALIB est un établi basé sur navigateur (interface TypeScript/JavaScript) qui capture les images des caméras du robot, exécute des algorithmes d'étalonnage basés sur OpenCV (intrinsèque : Pinhole FOV ≤120° et Fisheye Kannala-Brandt FOV >120° ; extrinsèque : multi-caméras ; œil-main : modes eye-in-hand et eye-to-hand), et valide la géométrie du plateau (damier simple ou ChArUco) en temps réel. Il prend en charge la capture d'images en direct à partir de robots Unitree (G1_D, G1 29-DoF, G1+, R1-A7-D, H2-D) via leurs chaînes cinématiques définies dans les fichiers URDF ; les dossiers d'images personnalisés sont également acceptés. Les résultats (matrices d'étalonnage) sont copiés vers le robot via une intégration en un clic.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots humanoïdes (G1, G1+, H1) et quadrupèdes (Go2, B2) ; cet outil est conçu spécifiquement pour étalonner les caméras intégrales aux robots Unitree et leurs bras modulaires (Z1) et mains dextres (Dex1, Dex3).
**Équivalent occidental :** Kalibr (ETH Zurich) — framework d'étalonnage de caméra et caméra-IMU ; ROS camera_calibration (Willow Garage / Open Robotics) — étalonnage intrinsèque mono-caméra ; outils internes de Boston Dynamics (non publics) — étalonnage œil-main pour bras humanoïdes
**Maturité :** Actif (★ 9, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/uni_calib
---
