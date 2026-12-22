---
## sophgo/ramdisk
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 53/100
**Problème résolu :** Fournir une configuration rootfs standard et des outils de compilation pour les SoCs de vision CV18xx de Sophgo, permettant l'assemblage rapide du système de fichiers et le déploiement pour les applications de vision embarquée.
**Comment ça marche :** Le dépôt contient une structure de répertoires pour construire des systèmes de fichiers racine : un dossier 'prebuild' avec des en-têtes de compilation croisée et des bibliothèques, un dossier 'target' divisé en configurations indépendantes de la plateforme (common) et dépendantes de la plateforme (overlay) qui fusionnent pendant la compilation, un dossier 'tools' avec des scripts et utilitaires pour la génération de rootfs, et un dossier 'configs' contenant des manifestes de liste de fichiers (.txt) et des configurations d'image device-tree (.its). Les langages sont principalement des scripts shell et des fichiers de configuration. Il cible les SoCs de la série CV18xx construits sur des cœurs RISC-V T-Head C906.
**Spécificité chinoise :** Sophgo (算能科技) est une fabless company chinoise qui fabrique les SoCs de vision CV18xx (dotés de cœurs RISC-V T-Head C906) pour lesquels cette configuration rootfs est conçue, ciblant particulièrement les cartes de vision embarquée telles que Milk-V Duo.
**Équivalent occidental :** Buildroot (Free Electrons / Communauté Buildroot), OpenEmbedded / meta-layers (Projet OpenEmbedded), Yocto Project (Fondation Linux)
**Maturité :** Actif (★ 1, 12 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/ramdisk
---
