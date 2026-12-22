---
## sophgo/sophon-sail
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Fournit une API C++ et Python unifiée pour déployer l'inférence d'apprentissage profond sur les TPU SOPHON, abstrayant l'accélération matérielle pour le décodage vidéo, le prétraitement d'images et l'inférence de modèles. Élimine le besoin d'appels directs à libsophon et simplifie l'intégration des pipelines de vision sur les processeurs de série BM et de série CV de Sophgo.
**Comment ça marche :** SAIL encapsule libsophon, sophon-ffmpeg et sophon-opencv dans une couche d'abstraction basée sur les tenseurs. L'interface C++ utilise pybind11 pour les liaisons Python ; supporte trois modes de déploiement : PCIe (cartes TPU discrètes sur hôtes x86), SoC (compilé de manière croisée pour les cœurs ARM Cortex-A sur les processeurs Sophgo BM168x et CV180x/CV181x), et ARM PCIe (hôtes ARM avec cartes BM discrètes). Le système de construction utilise CMake avec cibles de compilation configurables ; les dépendances incluent spdlog pour la journalisation et les bibliothèques tierces précompilées. Python 3 et les chaînes d'outils de compilation croisée sont requis pour les cibles non-x86.
**Spécificité chinoise :** Développé par Sophgo (算能), une fabless company de conception de puces basée à Pékin. La bibliothèque cible directement les TPU SoC BM1684/BM1684X/BM1688 de Sophgo et les processeurs de vision CV180x/CV181x utilisés dans Milk-V Duo et autres cartes embarquées RISC-V/ARM.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), pile de compilateur TVM (Apache Software Foundation), MediaPipe (Google)
**Maturité :** Actif (★ 20, 3 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/sophon-sail
---
