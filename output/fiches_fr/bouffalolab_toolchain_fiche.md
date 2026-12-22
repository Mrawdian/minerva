---
## bouffalolab/toolchain
**Type :** Tool
**Domaine :** Embarqué
**Score de pertinence :** 31/100
**Problème résolu :** Distribuer des chaînes d'outils de compilation croisée RISC-V pré-compilées (GCC 14.3, GCC XuanTie hérité, GCC Zephyr) pour les microcontrôleurs Bouffalo Lab et les processeurs RISC-V T-Head sur plusieurs plates-formes hôtes (macOS ARM64, Linux ARM64/x86_64, Windows x86_64), éliminant le besoin pour les développeurs de compiler à partir des sources.
**Comment ça marche :** Le référentiel agit comme centre de distribution pour les chaînes d'outils de compilation croisée basées sur GCC ciblant l'ISA RISC-V. Il fournit des binaires pré-compilés dans des archives tar.xz/7z pour GCC 14.3 (actuellement recommandé), XuanTie GCC v2.10.2 et v2.6.1 (variantes T-Head dépréciées), et Zephyr GCC 1.0.0-rc1 (déprécié). La chaîne d'outils est indépendante de l'hôte, supportant macOS ARM64, Linux ARM64, Linux x86_64 et Windows x86_64. Le référentiel contient des notes de version et des liens vers les binaires hébergés sur GitHub Releases ; aucun code source ni script de compilation n'est inclus.
**Spécificité chinoise :** Bouffalo Lab (博流智能, Nanjing) est un fabless indépendant de microcontrôleurs RISC-V sans fil (BL602/BL604, BL702–BL706, BL616/BL618, BL808). La chaîne d'outils supporte la compilation pour la ligne de microcontrôleurs RISC-V de Bouffalo et inclut une variante XuanTie GCC dépréciée pour les processeurs RISC-V T-Head (平头哥, unité puce d'Alibaba).
**Équivalent occidental :** GCC ARM Embedded (Arm), riscv-gnu-toolchain (RISC-V International), xPack GNU RISC-V Embedded GCC (Liviu Ionescu)
**Maturité :** Actif (★ 1, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/bouffalolab/toolchain
---
