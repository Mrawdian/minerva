---
## bouffalolab/toolchain
**Type :** Tool
**Domaine :** Embarqué
**Score de pertinence :** 31/100
**Problème résolu :** Fournir des chaînes d'outils de compilation croisée GCC précompilées pour le développement RISC-V ciblant les MCU sans fil Bouffalo Lab, les processeurs XuanTie (平头哥) de T-Head et le RTOS Zephyr, éliminant la nécessité de compiler les chaînes d'outils à partir des sources.
**Comment ça marche :** Le dépôt distribue les versions binaires de trois chaînes d'outils : GCC RISC-V 14.3.0 (norme actuelle), XuanTie GCC v2.10.2 et v2.6.1 dépréciés (ciblant les cœurs T-Head) et Zephyr GCC RISC-V déprécié. Chaque chaîne d'outils est empaquetée comme archive précompilée pour macOS ARM64, Linux ARM64, Linux x86_64 et Windows x86_64. Le dépôt lui-même contient uniquement les notes de version et les liens vers GitHub Releases ; les binaires réels sont hébergés séparément.
**Spécificité chinoise :** Bouffalo Lab (博流智能), une entreprise fabless indépendante basée à Nankin, conçoit des MCU sans fil RISC-V (BL602/BL604, BL702/BL704/BL706, BL616/BL618, BL808) et publie des chaînes d'outils pour le support de leur SDK et du RTOS Zephyr. Les variantes XuanTie GCC ciblent les extensions de processeur RISC-V de T-Head (平头哥, l'unité puce d'Alibaba).
**Équivalent occidental :** GCC RISC-V en amont (Free Software Foundation), SDK Zephyr (Linux Foundation)
**Maturité :** Actif (★ 1, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/bouffalolab/toolchain
---
