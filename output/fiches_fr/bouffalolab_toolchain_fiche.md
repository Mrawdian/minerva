---
## bouffalolab/toolchain
**Type :** Tool
**Domaine :** Edge AI
**Score de pertinence :** 31/100
**Problème résolu :** Fournit des chaînes d'outils de compilation croisée GCC précompilées pour cibles RISC-V, supportant spécifiquement les MCU Bouffalo Lab, les processeurs RISC-V XuanTie (T-Head), et le développement RTOS Zephyr sur plusieurs plateformes hôtes (macOS ARM64, Linux ARM64/x86_64, Windows x86_64).
**Comment ça marche :** Le référentiel distribue les compilations binaires de la chaîne d'outils RISC-V GCC 14.3.0 via GitHub Releases, ciblant la compilation ISA RISC-V. Rend obsolètes les variantes antérieures de XuanTie GCC (v2.10.2, v2.6.1) et Zephyr GCC, consolidant sur GCC 14.3 en amont. Supporte les plateformes hôtes : macOS ARM64, Linux ARM64, Linux x86_64, Windows x86_64. Vérification documentée sur Ubuntu 18.04+, Debian 10+, RHEL 8+, Windows 10/11.
**Spécificité chinoise :** Bouffalo Lab est une filiale de T-Head (平头哥), la division de conception de puces RISC-V d'Alibaba. Le projet a historiquement supporté la famille de processeurs RISC-V XuanTie et l'écosystème MCU Bouffalo Lab ; la migration vers GCC 14.3 reflète la consolidation de l'industrie loin des variantes de chaînes d'outils propriétaires.
**Équivalent occidental :** GCC (GNU Compiler Collection) en amont, backend RISC-V LLVM/Clang, SiFive GNU Toolchain
**Maturité :** Actif (★ 1, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/bouffalolab/toolchain
---
