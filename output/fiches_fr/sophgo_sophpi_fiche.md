---
## sophgo/sophpi
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 78/100
**Problème résolu :** Fournit un SDK unifié et un écosystème de paquets de support de carte pour les SoCs de vision CV180x/CV181x/SG200x de Sophgo, couvrant le bootloader, le noyau Linux, l'RTOS RT-Thread, AliOS, les pilotes de périphériques (capteurs, flash, panneaux d'affichage) et les bibliothèques TDL (inférence) pour accélérer la mise en place de dispositifs de vision embarquée et IoT.
**Comment ça marche :** Système de construction monolithique basé sur Git/repo (via manifeste repo et scripts shell) agrégeant les composants du micrologiciel : bootloader U-Boot, noyau Linux 5.10, noyau RTOS RT-Thread, pilotes de périphériques (capteurs d'image : GC2093, SC035HGS, OV OS08C10 ; contrôleurs flash : SPI-NOR/SPI-NAND ; panneaux d'affichage : protocoles BT656, RGB), SDK TDL pour inférence DNN (modèles YOLOv8, détection de points clés des mains) et applications de référence (caméra IP, sonnette intelligente). Cible les SoCs RISC-V T-Head C906 (CV180x/CV181x/SG200x) ; certaines cartes (SG2000/SG2002) intègrent également des cœurs ARM Cortex-A53. Langages principaux : C, scripts shell.
**Spécificité chinoise :** Sophgo est une fabless basée à Pékin concevant les SoCs de vision CV180x/CV181x/SG200x (basés sur des cœurs RISC-V T-Head et utilisés dans les cartes Milk-V Duo). Le SDK intègre RT-Thread (un RTOS d'origine shanghaïenne) et cible les capteurs et périphériques courants dans la fabrication IoT chinoise (puce Wi-Fi AIC8800, KGD DDR3 Etron, contrôleurs flash de fournisseurs chinois).
**Équivalent occidental :** Xilinx Vitis Embedded Platform, NXP i.MX SDK, Yocto Project (Linux Foundation)
**Maturité :** Actif (★ 61, 35 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/sophpi
---
