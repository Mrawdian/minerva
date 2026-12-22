---
## sophgo/ramdisk
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 53/100
**Problème résolu :** Générer des systèmes de fichiers racine pour les SoC SOPHGO de la série CV18xx en fusionnant des fichiers de configuration indépendants de la plateforme et spécifiques à la plateforme, réduisant les efforts manuels dans la compilation croisée et la création d'images Linux embarqué pour cette famille de puces.
**Comment ça marche :** Le projet organise les composants rootfs dans un répertoire prebuild (en-têtes/bibliothèques pour la compilation croisée), un répertoire target (fichiers communs indépendants de la plateforme et fichiers overlay spécifiques à la plateforme qui fusionnent lors de la construction), et des outils pour la génération rootfs. La gestion de la configuration utilise deux types de fichiers : des fichiers .txt listant le contenu du ramdisk et des fichiers .its pour la génération ITB (image tree blob). Les scripts de construction traitent ces configurations pour assembler l'image du système de fichiers final.
**Spécificité chinoise :** SOPHGO est un fournisseur de semi-conducteurs chinois spécialisé dans les processeurs d'IA en périphérie et CV18xx est leur gamme de produits SoC ; ce projet est l'infrastructure officielle de configuration rootfs et de construction pour les déploiements Linux embarqué de SOPHGO sur ces processeurs.
**Équivalent occidental :** Buildroot (Linux Foundation), OpenEmbedded, Yocto Project — cadres génériques rootfs/BSP ; à confirmer si SOPHGO maintient des correctifs spécifiques au fournisseur ou s'il s'agit d'une version amont Linux inmodifiée.
**Maturité :** Actif (★ 1, 12 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/ramdisk
---
