---
## sophgo/ramdisk
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 53/100
**Problème résolu :** Construire et configurer des systèmes de fichiers racine pour les SoCs de vision Sophgo CV18xx, en automatisant l'assemblage des fichiers spécifiques à la plateforme et indépendants de la plateforme, des images du noyau et des binaires de device-tree en artefacts de ramdisk amorçables.
**Comment ça marche :** Le dépôt fournit un cadre de construction avec trois composants principaux : prebuild (en-têtes de compilation croisée et bibliothèques pour CV18xx), target (système de surcouche de système de fichiers fusionnant les fichiers dépendants de la plateforme d'overlay/ dans la base commune/ commune) et tools (scripts pour générer des binaires ramdisk et ITB device-tree). Il est principalement basé sur shell/Makefile, conçu pour les SoCs de vision CV180x/CV181x de Sophgo construits sur des noyaux RISC-V T-Head C906. Le mécanisme de surcouche sépare les personnalisations spécifiques au SoC du contenu partagé du noyau et rootfs.
**Spécificité chinoise :** Sophgo (fabless company basée à Pékin) a conçu les SoCs de vision CV18xx et SG200x que cette configuration de ramdisk cible ; ces puces alimentent des plateformes comme Milk-V Duo et autres cartes edge-AI basées sur RISC-V.
**Équivalent occidental :** Buildroot (open source), Yocto Project (Linux Foundation), OpenWRT
**Maturité :** Actif (★ 1, 12 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/ramdisk
---
