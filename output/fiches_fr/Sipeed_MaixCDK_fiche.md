---
## Sipeed/MaixCDK
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 45/100
**Problème résolu :** Fournir un SDK C/C++ unifié pour construire des applications de vision et d'IA sur les cartes Maix de Sipeed (MaixCAM avec Sophgo SG2002) et Linux, intégrant l'inférence de réseaux de neurones accélérée matériellement, les algorithmes classiques de vision par ordinateur (détection QR/AprilTag, suivi de couleur) et les abstractions de périphériques (caméra, affichage, UART, I2C, SPI, GPIO, PWM, ADC).
**Comment ça marche :** MaixCDK est un framework C/C++ superposant l'inférence d'IA accélérée matériellement, la vision basée sur OpenCV et les E/S périphériques au-dessus du Sophgo SG2002 (MaixCAM) et Linux générique. Il encapsule l'exécution de modèles sur appareil (classificateur, détecteur, segmenteur), les algorithmes de vision classiques (suivi de blob, reconnaissance QR/AprilTag) et les pilotes de périphériques (capteur de caméra, affichage, série, I2C, SPI, GPIO, PWM, ADC). Le SDK est multiplateforme : support complet pour MaixCAM et MaixCAM-Pro ; support partiel pour Linux générique. Le système de compilation gère la compilation en un clic et le débogage en ligne. Une liaison Python parallèle (MaixPy) maintient les APIs synchronisées.
**Spécificité chinoise :** Sipeed (Shenzhen) fabrique des cartes de développement peu coûteuses, notamment la ligne MaixCAM construite autour du Sophgo SG2002 (un SoC conçu à Pékin avec des cœurs RISC-V T-Head). MaixCDK cible cette famille de cartes comme sa plateforme matérielle principale tout en supportant également les environnements Linux génériques.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft)
**Maturité :** Actif (★ 1 sur Gitee, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Sipeed/MaixCDK
---
