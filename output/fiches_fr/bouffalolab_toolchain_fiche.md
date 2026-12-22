---
## bouffalolab/toolchain
**Type :** Tool
**Domaine :** Embarqué
**Score de pertinence :** 31/100
**Problème résolu :** Fournir des chaînes d'outils GCC de compilation croisée précompilées ciblant les processeurs RISC-V (SoCs Bouffalo Lab et cœurs T-Head XuanTie) sur plusieurs plateformes hôtes (macOS ARM64, Linux ARM64/x86_64, Windows x86_64), éliminant le besoin pour les développeurs de construire les chaînes d'outils à partir des sources.
**Comment ça marche :** Le dépôt distribue des versions binaires de GCC 14.3.0 pour cibles RISC-V, XuanTie GCC hérité (v2.10.2, v2.6.1, maintenant obsolète), et Zephyr GCC RISC-V obsolète. La chaîne d'outils cible les variantes de processeurs RISC-V T-Head XuanTie et supporte le développement avec Zephyr RTOS et Bouffalo Lab SDK. Les artefacts de compilation sont publiés sous forme d'archives compressées (.tar.xz sur Unix, .7z sur Windows) via Versions GitHub ; le dépôt lui-même contient uniquement les notes de version et les tableaux de versions. Les plateformes hôtes supportées couvrent macOS ARM64, Linux ARM64, Linux x86_64, et Windows x86_64, avec les exigences de version du système d'exploitation documentées (Ubuntu 18.04+, Debian 10+, RHEL 8+, Windows 10/11).
**Spécificité chinoise :** Bouffalo Lab (博流智能), une entreprise fabless indépendante basée à Nanjing, conçoit des MCUs sans fil RISC-V (BL602/BL604, BL702/BL704/BL706, BL616/BL618, BL808) et maintient cette distribution de chaîne d'outils. Le dépôt inclut le XuanTie GCC obsolète, qui cible les cœurs RISC-V T-Head (平头哥, unité de semi-conducteurs d'Alibaba) utilisés dans certains SoCs multi-cœurs Bouffalo Lab tels que le BL808.
**Équivalent occidental :** Distribution de chaîne d'outils GCC RISC-V, arm-gnu-toolchain
**Maturité :** Actif (★ 1, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/bouffalolab/toolchain
---
