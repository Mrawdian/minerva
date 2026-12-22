---
## rtthread/smart-build
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 61/100
**Problème résolu :** Système de compilation pour compiler le noyau RT-Thread, rootfs (via Busybox) et bootloader pour RT-Thread 'smart' en utilisant OpenEmbedded/Bitbake comme couche meta, ciblant les plates-formes ARM64 émulées et réelles.
**Comment ça marche :** meta-smart est une couche OpenEmbedded qui dépend d'openembedded-core et bitbake. Le flux de compilation télécharge une chaîne d'outils croisée smart-gcc (déployée dans build/toolchain/), compile Busybox en rootfs ext4.img, puis compile le noyau RT-Thread en produisant rtthread.bin. Configuration de l'environnement via source smart-env ; compilation des cibles qemuarm64 et autres machines ARM64. Des conteneurs Docker (Ubuntu 24.04) sont fournis pour isoler l'environnement de compilation. Langages : scripts shell, Python (kconfiglib, scons) ; les recettes Bitbake pilotent la compilation.
**Spécificité chinoise :** RT-Thread (睿赛德科技, Shanghai) est le RTOS en cours de compilation ; ce dépôt est l'infrastructure officielle de compilation de RT-Thread, hébergée sur le miroir de l'organisation Gitee de RT-Thread.
**Équivalent occidental :** Yocto/OpenEmbedded (Linux Foundation) avec couches BSP fournisseur, Buildroot (open-source, utilisé par de nombreux fournisseurs d'appareils embarqués)
**Maturité :** Expérimental (mis à jour 2025-08)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/rtthread/smart-build
---
