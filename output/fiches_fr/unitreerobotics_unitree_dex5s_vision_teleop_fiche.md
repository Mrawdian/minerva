---
## unitreerobotics/unitree_dex5s_vision_teleop
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Activer la téléopération en temps réel basée sur la vision monoculaire du bras manipulateur dextéreux Unitree Dex5-S, en mappant les points clés RGB de la main nue aux angles articulaires du robot sans capteurs de profondeur ni gants de données. Le système inclut un repositionnement adaptatif des extrémités des doigts ajusté à la cinématique de la main et une console de surveillance basée sur le web.
**Comment ça marche :** Application Python 3.10 sur Linux x86_64 avec deux backends de pose de main : MediaPipe (détection de points clés 2D basée sur CPU) et HaMeR (récupération de maille 3D de la main accélérée par GPU via NVIDIA CUDA). L'entrée de caméra USB alimente le suivi de pose en temps réel ; un moteur de repositionnement cinématique mappe les points clés de la main détectés aux angles articulaires du Dex5-S ; la simulation MuJoCo affiche la pose cible en temps réel. Une console web basée sur Flask (port 8090) diffuse en continu le squelette 3D et l'état du robot via WebSocket. La commande physique communique via le SDK2 d'Unitree (basé sur DDS) vers le matériel réel. Le flux de travail d'étalonnage utilise des séquences de cinq gestes pour adapter à de nouveaux modèles de caméra ou opérateurs.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes et humanoïdes, des actionneurs de préhenseurs et des mains dextérieuses ; ce projet cible spécifiquement la main Dex5-S comme cible de téléopération. La base de code intègre le SDK2 propriétaire d'Unitree pour la communication avec le robot.
**Équivalent occidental :** Mobile ALOHA, variantes de suivi de main Surya OCR (Datalab), LeRobot (Hugging Face)
**Maturité :** Actif (★ 12, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_dex5s_vision_teleop
---
