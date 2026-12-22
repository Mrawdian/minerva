---
## sophgo/bootloader-arm64
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 56/100
**Problème résolu :** Fournit une implémentation de bootloader pour les puces IA Sophon de Sophgo (famille BM1684). Active l'initialisation de la séquence de démarrage et le chargement du noyau sur les SoCs d'inférence basés sur ARM64.
**Comment ça marche :** Écrit en C avec architecture ARM64 ciblant les SoCs TPU Sophgo de classe BM1684. Le système de construction utilise des scripts shell et des makefiles, dépendant de gcc-linaro-6.3.1 (compilateur croisé aarch64), device-tree-compiler et u-boot-tools. S'intègre avec une construction de noyau Linux (linux-arm64) et une distribution d'espace utilisateur (Ubuntu focal). Le processus de construction génère des binaires de bootloader et des artefacts .deb de noyau/pilote/bibliothèque pour déploiement sur le SoC.
**Spécificité chinoise :** Sophgo (算能科技) est une entreprise fabless chinoise qui fabrique la famille de SoCs TPU d'inférence basés sur ARM Cortex-A BM1684/BM1684X/BM1688 ; ce bootloader est le firmware de démarrage officiel pour ces puces.
**Équivalent occidental :** U-Boot (Denx), personnalisations Das U-Boot pour SoCs ARM (ARM/Linaro)
**Maturité :** Actif (★ 13, 26 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/bootloader-arm64
---
