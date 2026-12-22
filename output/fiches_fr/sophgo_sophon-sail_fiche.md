---
## sophgo/sophon-sail
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Simplifier le déploiement de l'inférence deep-learning et du prétraitement de vision (décodage, redimensionnement, normalisation) sur les accélérateurs TPU SOPHON en fournissant des APIs C++ et Python unifiées qui encapsulent les bibliothèques bas niveau libsophon, bmcv, sophon-ffmpeg et sophon-opencv avec des chemins accélérés par le matériel pour chaque étape.
**Comment ça marche :** SAIL (SOPHON Artificial Intelligent Library) encapsule quatre bibliothèques SOPHON essentielles (runtime libsophon, traitement d'images bmcv, décodage vidéo sophon-ffmpeg, E/S d'images sophon-opencv) dans des interfaces C++ et Python ; prend en charge trois modes de déploiement—PCIe (hôte x86), SOC (ARM SoC compilé de manière croisée) et ARM_PCIe (ARM compilé de manière croisée avec carte BM168x)—utilisant le système de compilation CMake avec PYTHON_EXECUTABLE, LIBSOPHON_BASIC_PATH, FFMPEG_BASIC_PATH et OPENCV_BASIC_PATH configurables ; fournit la gestion de la mémoire Tensor et une compilation optionnelle réservée au runtime (ONLY_RUNTIME=ON) qui exclut les modules multimédias.
**Spécificité chinoise :** SOPHON est la ligne d'accélérateurs TPU propriétaires de SOPHGO ; SOPHGO est une entreprise de conception de puces IA basée à Pékin. La bibliothèque cible les produits TPU BM168x et BM1688 de SOPHGO, qui font partie de l'écosystème d'accélérateurs chinois en concurrence avec les cartes d'inférence NVIDIA.
**Équivalent occidental :** TensorRT (NVIDIA), OpenVINO (Intel), TVM (Apache)
**Maturité :** Actif (★ 20, 3 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/sophon-sail
---
