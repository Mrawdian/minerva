---
## sophgo/bootloader-arm64 [MODIFIÉ]
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 56/100
**Problème résolu :** Fournir un bootloader et un package de support de carte (BSP) pour les SoC d'inférence IA BM1684/BM1684X/BM1688 de Sophgo pour activer le démarrage du noyau Linux et l'initialisation du système sur les cœurs ARM Cortex-A.
**Comment ça marche :** Le référentiel contient le code source du bootloader et les scripts de compilation ciblant les SoC d'inférence TPU de la famille BM1684 de Sophgo (architecture ARM Cortex-A). Le système de compilation repose sur une chaîne d'outils de compilation croisée ARM Linaro GCC 6.3.1, un système de fichiers de base Ubuntu focal, et des outils de compilation de device-tree (dtc, u-boot-tools). Le processus de compilation génère des images du noyau, des binaires device-tree, et des paquets de système de fichiers (format .deb) qui s'intègrent avec libsophon (la bibliothèque d'exécution Sophgo) et les composants middleware (FFmpeg, OpenCV). La compilation est orchestrée via des scripts shell avec DFSS (un outil de miroir Tsinghua) pour les téléchargements de chaîne d'outils et de distribution.
**Spécificité chinoise :** Sophgo (算能科技), une fabless company de conception de puces basée à Pékin, conçoit les SoC d'inférence TPU BM1684/BM1684X/BM1688 pour lesquels ce bootloader est le point d'entrée ; la chaîne de compilation inclut des paquets middleware spécifiques à Sophgo (sophon-ffmpeg, sophon-opencv) et s'intègre avec libsophon, la bibliothèque d'exécution de Sophgo.
**Équivalent occidental :** Yocto Project (Linux Foundation), bootloaders SoC personnalisés pour accélérateurs d'inférence
**Maturité :** Actif (★ 13, 26 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/bootloader-arm64
---
