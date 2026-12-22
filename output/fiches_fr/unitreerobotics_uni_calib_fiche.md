---
## unitreerobotics/uni_calib
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Rationalisez l'étalonnage multi-caméra (intrinsèque, extrinsèque, hand-eye) pour robots quadrupèdes et humanoïdes en automatisant la capture d'images, le calcul d'étalonnage et le déploiement des résultats via une interface basée sur navigateur, éliminant les flux de travail d'étalonnage manuel et réduisant le temps de configuration.
**Comment ça marche :** Atelier basé sur navigateur pour robots Unitree (G1, H2, R1, etc.) supportant l'étalonnage intrinsèque (OpenCV trou d'épingle k1/k2/p1/p2/k3, Kannala-Brandt KB4 fisheye), extrinsèque (paires stéréo) et hand-eye (modes eye-in-hand et eye-to-hand). Accepte les damiers ou les damiers ChArUco ; effectue la guidance de mise au point en temps réel, la validation des paramètres de damier, la détection de flou/reflets et la localisation des coins. Les résultats (JSON/YAML) sont déployables sur le robot via copie en un clic. Interface bilingue (chinois/anglais). Aucune liste explicite de bibliothèques externes fournie dans le README.
**Spécificité chinoise :** Hébergé sur Gitee/GitHub par unitreerobotics (Unitree Robotics, fabricant chinois de robots quadrupèdes/humanoïdes) ; aucune spécificité chinoise particulière au-delà de l'auteur, au-delà du ciblage de leurs plates-formes de robots propriétaires.
**Équivalent occidental :** Outils d'étalonnage OpenCV (cv2.calibrateCamera, cv2.fisheye.calibrate), Kalibr (ETH Zurich, extrinsèque multi-caméra), packages d'étalonnage hand-eye industriels ROS
**Maturité :** Actif (★ 7, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/uni_calib
---
