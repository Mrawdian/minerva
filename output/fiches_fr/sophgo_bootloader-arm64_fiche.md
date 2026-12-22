---
## sophgo/bootloader-arm64
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 56/100
**Problème résolu :** Fournit le bootloader et le Board Support Package (BSP) pour les puces IA Sophon de Sophgo (BM1684/BM1684X/BM1688), permettant le démarrage bare-metal et le chargement du noyau sur les cœurs ARM Cortex-A. Automatise la compilation croisée et l'empaquetage d'image pour la plateforme SoC ciblant Ubuntu sur ARM64.
**Comment ça marche :** Écrit en C et scripts shell, le bootloader utilise la chaîne d'outils de compilation croisée Linaro GCC 6.3.1 (aarch64-linux-gnu) et les outils U-Boot pour la construction ARM64. Il orchestre l'assemblage du noyau et du rootfs via les scripts envsetup.sh, s'intègre aux middlewares Sophon (FFmpeg, OpenCV) et aux bibliothèques runtime libsophon distribuées en tant que paquets .deb, et se construit par rapport à un rootfs Ubuntu focal précompilé. Le système de compilation copie les binaires propriétaires du noyau et des middlewares dans une image de système de fichiers intermédiaire.
**Spécificité chinoise :** Sophgo (Beijing, fabless) conçoit les SoCs TPU d'inférence Sophon BM1684/BM1684X/BM1688 avec cœurs ARM Cortex-A ; ce bootloader fournit le démarrage de premier et deuxième étage ainsi que l'empaquetage du noyau/modules pour ces puces, intégrant le runtime propriétaire de Sophgo (libsophon) et les bibliothèques média dans l'image système déployée.
**Équivalent occidental :** U-Boot SPL + U-Boot mainline (DENX / community), Yocto Project (Linux Foundation), ARM Trusted Firmware (Arm), ou BSPs propriétaires tels que Xilinx Petalinux (Xilinx/AMD)
**Maturité :** Actif (★ 13, 26 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/bootloader-arm64
---
