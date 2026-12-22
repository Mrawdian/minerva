---
## sophgo/libsophon
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 71/100
**Problème résolu :** Fournir les pilotes Linux et les bibliothèques d'exécution (modules noyau, TPU/VPU/JPU/VPP runtime, bibliothèques de codecs image/vidéo) pour activer les charges de travail d'inférence et de traitement multimédia sur les SoCs d'accélération IA Sophgo BM168x et SG200x.
**Comment ça marche :** libsophon comprend les pilotes noyau Linux (modules TPU, VPU, JPU, VPP), la bibliothèque d'exécution bmlib, le runtime d'inférence TPU (bmrt) et la bibliothèque de traitement d'images bmcv. Le système de compilation utilise CMake avec Ninja ou Make. Supporte l'hôte PCIe x86_64 (cibles x86 et ARM64) et la compilation croisée LoongArch64 via fichiers de chaîne d'outils. Chargement du microprogramme et initialisation du dispositif via l'utilitaire bm-smi. La suite de tests inclut bmrt_test pour l'inférence INT8 statique sur BM1684x.
**Spécificité chinoise :** Sophgo (算能科技), une entreprise de conception de puces fabless basée à Pékin, conçoit les SoCs d'inférence TPU BM1684/BM1684X/BM1688 (cœurs ARM Cortex-A) et les SoCs de vision CV180x/SG200x (T-Head C906/C908 RISC-V hybride + ARM Cortex-A53) que ce pilote et ce runtime ciblent.
**Équivalent occidental :** NVIDIA CUDA Driver + CUDA Runtime (NVIDIA), Intel OpenVINO (Intel), Qualcomm Hexagon SDK (Qualcomm)
**Maturité :** Actif (★ 28, 17 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/libsophon
---
