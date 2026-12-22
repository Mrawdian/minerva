---
## sophgo/bootloader-arm64
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 56/100
**Problème résolu :** Fournir un bootloader pour les puces IA Sophon (famille de SoC BM1684) qui initialise le matériel, charge le noyau Linux et active la pile logicielle complète, incluant les bibliothèques d'inférence IA et les frameworks multimédias.
**Comment ça marche :** Écrit en C et assembleur (aarch64), compilé avec la chaîne croisée gcc-linaro 6.3.1 ciblant l'architecture ARM64. Intègre la compilation du device-tree, les outils U-Boot et le chargement de l'image du noyau. Le processus de compilation dépend de libsophon (bibliothèque de runtime IA), sophon-ffmpeg, sophon-opencv et d'un rootfs basé sur Debian focal. Produit des images amorçables et des paquets .deb pour le SoC BM1684.
**Spécificité chinoise :** Développé par Sophgo, un fournisseur chinois de puces IA spécialisé dans les processeurs d'inférence embarqués. BM1684 est leur accélérateur IA primaire pour les datacenters et les environnements embarqués. Le bootloader est essentiel pour démarrer l'écosystème propriétaire SoC de Sophgo dans les déploiements de production.
**Équivalent occidental :** U-Boot (bootloader ARM/RISC-V), Barebox (framework de bootloader embarqué), Tianocore EDK2 (firmware UEFI)
**Maturité :** Actif (★ 13, 26 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/bootloader-arm64
---
