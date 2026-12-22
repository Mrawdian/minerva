---
## Sipeed/MaixCDK
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 45/100
**Problème résolu :** Fournir un SDK C/C++ unifié pour construire des applications de vision et d'IA sur les cartes Sipeed Maix (MaixCAM avec SoC Sophgo SG2002), en abstraisant l'accélération matérielle et les E/S périphériques afin que les développeurs n'aient pas besoin d'écrire de pilotes bas niveau.
**Comment ça marche :** MaixCDK est un framework C/C++ en couches au-dessus des cartes série Maix de Sipeed ; il encapsule l'inférence IA accélérée matériellement (classification, détection, segmentation), les algorithmes de vision basés sur OpenCV (détection de couleur, reconnaissance QR/AprilTag, suivi de ligne) et les périphériques courants (UART, I2C, SPI, GPIO, PWM, ADC, caméra, affichage). Construit sur Linux pour MaixCAM (Sophgo SG2002, cœur T-Head C906) et les systèmes Linux courants. Accompagné par MaixPy (liaisons Python avec API synchronisées), MaixVision (IDE avec aperçu d'image en direct) et MaixHub (référentiel d'applications). La compilation utilise CMake et des scripts de construction en une seule commande.
**Spécificité chinoise :** Sipeed (矽速科技, Shenzhen) conçoit des cartes de développement à bas coût, notamment la série MaixCAM ; MaixCDK cible le SoC SG2002 de Sopho, qui intègre un cœur RISC-V T-Head C906. Le SDK fait partie de l'écosystème intégré de Sipeed (MaixCDK + MaixPy + MaixVision + MaixHub) pour le prototypage rapide sur des plateformes matérielles chinoises accessibles.
**Équivalent occidental :** OpenCV (Itseez/Intel), MediaPipe (Google), ONNX Runtime (Microsoft), TensorFlow Lite (Google)
**Maturité :** Actif (★ 1 sur Gitee, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Sipeed/MaixCDK
---
