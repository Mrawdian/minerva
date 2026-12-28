---
## sophgo/ramdisk [MODIFIÉ]
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 53/100
**Problème résolu :** Construire et configurer des systèmes de fichiers racine (ramdisk et images disque) pour les SoC de vision Sophgo CV18xx, en organisant les fichiers indépendants et dépendants de la plate-forme et en générant des artefacts itb (FIT) amorçables.
**Comment ça marche :** Le référentiel fournit une structure de répertoires et des outils pour assembler un rootfs à partir d'une couche de base commune (common/) superposée avec des configurations variant selon le SoC (overlay/). Les fichiers de configuration au format .txt spécifient les listes de fichiers pour le contenu du ramdisk ; les fichiers .its pilotent la génération d'images FIT. Prebuild contient des en-têtes et des bibliothèques de compilation croisée ; tools/ contient des scripts shell et des binaires pour la création d'images. Les cibles sont CV180x et CV181x (cœurs RISC-V T-Head C906), et par extension les variantes SG200x utilisées dans les cartes Milk-V Duo.
**Spécificité chinoise :** Sophgo (Beijing, fabless) conçoit les SoC de vision CV180x/CV181x au cœur de cette configuration ramdisk. La famille CV18xx combine des cœurs CPU RISC-V T-Head avec un traitement de vision dédié, déployés dans des plates-formes d'inférence en périphérie comme Milk-V Duo.
**Équivalent occidental :** Buildroot (open source), Yocto Project (Linux Foundation), OpenWrt, fournissant chacun des cadres d'assemblage rootfs pour Linux embarqué sur divers SoC
**Maturité :** Actif (★ 1, 12 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/ramdisk
---
