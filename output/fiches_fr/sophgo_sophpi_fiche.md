---
## sophgo/sophpi
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 78/100
**Problème résolu :** Fournir un SDK open-source et un BSP pour la famille de SoC de vision par ordinateur SOPHGO CV18xx/SG200x, permettant le développement de micrologiciel sur plusieurs chemins d'amorçage (SPI-NOR, SPI-NAND, eMMC) et choix de système d'exploitation (Linux, RT-Thread, AliOS) sans dépendre de chaînes d'outils propriétaires.
**Comment ça marche :** Le système de compilation (basé sur Makefile avec scripts envsetup) orchestre la compilation du chargeur d'amorçage (U-Boot/FSBL), du noyau Linux (5.10), des pilotes de périphériques (capteurs : GC2093, SC035HGS, OV OS08C10 ; contrôleurs d'affichage : ST7789P3, GC9307 ; stockage : mémoire flash SPI-NOR/NAND), du noyau RTOS RT-Thread et du micrologiciel d'application. Inclut les pilotes de capteurs, l'ajustement du pipeline ISP, la configuration DDR et les définitions du dispositif au niveau de la carte pour les variantes cv1800/cv1801/cv1810/cv1811/cv1812/cv1815/cv1900/cv1901/cv1842. Documentation multilingue (CN+EN) et gestion du manifeste de référentiel (arborescence XML).
**Spécificité chinoise :** SOPHGO est une entreprise chinoise de semi-conducteurs concevant la famille de processeurs de vision CV18xx pour les applications d'IA en périphérie ; il s'agit de leur implémentation SDK de référence officielle. Le projet démontre l'intégration avec les composants de l'écosystème chinois : AliOS (Alibaba), RT-Thread (RTOS open-source populaire dans l'IoT/robotique chinoise) et capteurs/périphériques chinois (HiMax, GalaxyCore, SmartSens, Etron DDR3 KGDs).
**Équivalent occidental :** Raspberry Pi (broadcom-bsp), Xilinx Vivado/PetaLinux (Zynq), NXP i.MX BSP (couches Linux Foundation Yocto)
**Maturité :** Actif (★ 61, 35 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/sophpi
---
