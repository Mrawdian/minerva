---
## sophgo/sophon-sail
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Fournit une couche API unifiée C++ et Python pour déployer l'inférence d'apprentissage profond sur les TPU SOPHON, en abstraisant l'accélération matérielle pour le décodage vidéo, le prétraitement d'images et l'inférence de modèles.
**Comment ça marche :** SAIL (SOPHON Artificial Intelligent Library) encapsule les API de bas niveau libsophon, sophon-ffmpeg, sophon-opencv et bmruntime. Il offre des liaisons C++ (via le système de compilation CMake) et des liaisons Python (via pybind11) pour l'inférence, le décodage vidéo et le traitement d'images avec accélération matérielle sur les SoC SOPHON. Supporte les modes de compilation : PCIe (hôte x86), SOC (compilation croisée pour ARM Cortex-A sur les SoC SOPHON) et arm_PCIe (compilation croisée pour les hôtes ARM avec cartes TPU BM168x). La mémoire tensorielle est gérée automatiquement.
**Spécificité chinoise :** SAIL cible les SoC équipés de TPU SOPHON de Sophgo (算能) (série BM1684/BM1684X/BM1688 avec cœurs ARM Cortex-A). La bibliothèque est conçue pour simplifier les flux de travail de déploiement sur le matériel d'inférence de Sophgo.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), TVM (Apache)
**Maturité :** Actif (★ 20, 3 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/sophon-sail
---
