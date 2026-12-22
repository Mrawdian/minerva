---
## sophgo/libsophon
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 71/100
**Problème résolu :** Fournit les pilotes du noyau Linux et les bibliothèques d'exécution pour les puces accélératrices IA Sophgo (modules TPU, VPU, JPU, VPP), permettant l'intégration des processeurs Sophgo dans les systèmes IA embarqués et périphériques sans dépendances binaires propriétaires.
**Comment ça marche :** libsophon comprend les pilotes du noyau Linux (module sg_x86_pcie_device), la bibliothèque d'exécution bmlib, le runtime TPU, bmcv (bibliothèque de vision par ordinateur), et les outils système (bm-smi). Écrit en C/C++, il utilise le système de construction CMake/Ninja et supporte la compilation croisée pour les architectures x86_64, ARM64 (aarch64) et loongarch64 via des fichiers de chaîne d'outils. Chargement du microprogramme via le mécanisme /lib/firmware ; inclut bmrt_test pour la validation de l'inférence sur modèles quantifiés statiquement.
**Spécificité chinoise :** Sophgo est un fournisseur chinois de puces IA ; libsophon est la pile officielle de pilotes et d'exécution pour ses processeurs BM1684x et connexes. Aucune intégration avec les services WeChat/Alipay/Baidu ; purement une couche d'activation matérielle spécifique aux blocs IP TPU/VPU/JPU/VPP de Sophgo.
**Équivalent occidental :** Pile de pilotes NVIDIA CUDA avec libnvjitlink (accélération GPU), Xilinx Runtime (XRT) pour calcul hétérogène FPGA, runtime Intel OpenVINO pour accélérateurs d'inférence x86
**Maturité :** Actif (★ 28, 17 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/libsophon
---
