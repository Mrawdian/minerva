---
## sophgo/bootloader-arm64
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 56/100
**Problème résolu :** Fournit le code du chargeur d'amorçage et du package de support de la carte (BSP) pour les puces IA Sophon de Sophgo (TPU SoCs BM1684/BM1684X/BM1688 et TPU SoCs de vision SG200x), permettant le démarrage complet du système d'exploitation sur les architectures ARM Cortex-A et RISC-V T-Head.
**Comment ça marche :** Le système de compilation (chaîne d'outils basée sur Python téléchargée via DFSS, configuration d'environnement bash) génère un chargeur d'amorçage et un BSP Linux ciblant ARM64 (aarch64-linux-gnu). La compilation dépend de GCC Linaro 6.3.1, du compilateur device-tree, des outils U-Boot et d'un système de fichiers racine Ubuntu basé sur focal. La compilation produit des paquets .deb pour les modules du noyau, les bibliothèques middleware FFmpeg/OpenCV et la exécution libsophon ; le résultat est destiné à s'exécuter sur les cartes de classe BM1684.
**Spécificité chinoise :** Sophgo (Beijing) est une fabless company de conception de puces qui conçoit les TPU SoCs d'inférence BM1684/BM1684X/BM1688 et les TPU SoCs de vision SG200x/SG2000/SG2002 (construits sur les cœurs RISC-V T-Head et ARM Cortex-A53) ciblés par ce chargeur d'amorçage.
**Équivalent occidental :** Yocto Project (Linux Foundation), Buildroot (open source)
**Maturité :** Actif (★ 13, 26 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/bootloader-arm64
---
