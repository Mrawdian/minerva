---
## rtthread/smart-build
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 61/100
**Problème résolu :** Construire le noyau, le système de fichiers racine et le chargeur d'amorçage pour RT-Thread (睿赛德科技) RTOS sur ARM et autres architectures en utilisant le système de recettes basé sur des couches d'OpenEmbedded et Bitbake.
**Comment ça marche :** meta-smart est une couche OpenEmbedded qui étend openembedded-core avec des recettes spécifiques à RT-Thread. Le flux de compilation est orchestré par Bitbake : télécharge une chaîne d'outils croisés GCC, compile busybox pour le système de fichiers racine (ext4.img), puis construit le noyau RT-Thread (rtthread.bin). Supporte plusieurs machines (qemuarm64 et autres) via des définitions de machines. Fourni dans les environnements natifs Ubuntu 22.04 et Docker (Ubuntu 24.04) ; utilise Python (scons, kconfiglib) aux côtés de Bash/Bitbake.
**Spécificité chinoise :** RT-Thread est un système d'exploitation temps réel open-source basé à Shanghai (Apache-2.0) avec un large support ARM et RISC-V. Cette couche de compilation permet la distribution binaire du micrologiciel RT-Thread via l'outil standard industriel Yocto/OpenEmbedded, ciblant tout SoC que RT-Thread supporte (y compris GigaDevice GD32, WCH CH32, HPMicro et cartes Allwinner).
**Équivalent occidental :** Yocto/OpenEmbedded, système de compilation west de Zephyr
**Maturité :** Expérimental (mis à jour 2025-08)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/rtthread/smart-build
---
