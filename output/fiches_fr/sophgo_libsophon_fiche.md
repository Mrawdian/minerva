---
## sophgo/libsophon [MODIFIÉ]
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 71/100
**Problème résolu :** Fournit une pile de pilotes noyau Linux et de bibliothèque runtime en espace utilisateur (modules TPU/VPU/JPU/VPP, bmlib, TPU runtime, bmcv traitement d'images) pour exécuter des charges de travail d'inférence sur les accélérateurs IA Sophgo BM168x et SG200x.
**Comment ça marche :** libsophon comprend des pilotes noyau Linux pour les unités matérielles TPU, VPU, JPU et VPP ; une bibliothèque runtime (bmlib) pour la gestion de la mémoire et des périphériques ; un runtime d'inférence TPU (bmrt) supportant les modèles quantifiés INT8 statiques ; et bmcv pour le traitement d'images/vidéos on-chip. Écrit en C/C++, il se compile via CMake/Ninja ciblant les architectures hôte PCIe (x86_64, ARM64) et LoongArch64, avec des chaînes de compilation croisée fournies. Les modèles TPU sont chargés et exécutés via bmrt_test et d'autres utilitaires runtime ; les fichiers micrologiciel (a53lite_pkg.bin) sont chargés dans les SoCs BM1684/BM1684X (CPU ARM Cortex-A + accélérateurs dédiés).
**Spécificité chinoise :** Sophgo (算能科技), une entreprise de conception de puces sans usine basée à Pékin, conçoit les SoCs TPU d'inférence BM168x et les SoCs vision SG200x (qui combinent des cœurs RISC-V C906 T-Head avec ARM Cortex-A53 sur SG2002) que ce runtime cible. La bibliothèque est essentielle au fonctionnement des accélérateurs Sophgo déployés dans les cartes Milk-V Duo et les appareils d'inférence edge.
**Équivalent occidental :** NVIDIA CUDA Toolkit, Intel oneAPI, Qualcomm Hexagon SDK
**Maturité :** Actif (★ 28, 17 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/libsophon
---
