---
## rtthread/smart-build
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 61/100
**Problème résolu :** Fournir un framework de compilation (couche OpenEmbedded) pour cross-compiler le noyau RT-Thread RTOS, le bootloader et le système de fichiers racine (via Busybox) pour plusieurs cartes cibles ARM et ARM64, en utilisant Bitbake comme orchestrateur de compilation.
**Comment ça marche :** meta-smart est une couche OpenEmbedded qui dépend de openembedded-core et bitbake. Le flux de compilation télécharge une chaîne d'outils de cross-compilation smart-gcc, compile busybox pour générer l'image rootfs ext4.img, puis compile le noyau RT-Thread pour produire rtthread.bin. Les cibles supportées incluent qemuarm64 et autres cartes ARM/ARM64. La configuration de compilation est gérée via des scripts d'environnement shell et des recettes bitbake. Un conteneur Docker (Ubuntu 24.04) est fourni pour standardiser l'environnement de compilation hôte.
**Spécificité chinoise :** RT-Thread (睿赛德科技, Shanghai Real-Thread) est un RTOS open-source chinois ; ce dépôt est la couche de compilation officielle pour compiler les noyaux RT-Thread pour les cibles embarquées. Le projet intègre le noyau RT-Thread avec les outils Open Embedded standards pour supporter les flux de work de cross-compilation rapides.
**Équivalent occidental :** Couches Yocto/OpenEmbedded pour d'autres RTOS (p. ex., couche Zephyr dans Zephyr SDK (Linux Foundation)), Poky (Yocto Project), buildroot pour les systèmes Linux embarqués (communauté du noyau Linux)
**Maturité :** Expérimental (mis à jour 2025-08)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/rtthread/smart-build
---
