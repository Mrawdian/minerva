---
## sophgo/fsbl
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 61/100
**Problème résolu :** Fournir un First Stage Boot Loader (FSBL) pour les SoCs série CV18xx de Sophgo, agissant comme l'étape BL2 d'ARM Trusted Firmware (ATF) pour initialiser le processeur avant le chargement du système d'exploitation principal.
**Comment ça marche :** FSBL est un bootloader bas niveau écrit en C et assembleur qui initialise les SoCs de vision Sophgo CV18xx (CV180x/CV181x). Il effectue une configuration matérielle précoce et une passation à l'étape de démarrage suivante. La série CV18xx utilise des cœurs RISC-V T-Head C906 (et ARM Cortex-A53 sur les variantes SG2000/SG2002). Le projet s'intègre à la séquence de démarrage ATF/BL2, nécessitant une familiarité avec les plans mémoire des SoCs Sophgo et l'initialisation des périphériques.
**Spécificité chinoise :** Sophgo (fabless company basée à Beijing) conçoit les SoCs de vision CV18xx/SG200x que ce bootloader cible. Ces processeurs basés sur RISC-V sont utilisés dans les cartes Milk-V Duo et d'autres applications de vision embarquée basées sur Sophgo dans l'écosystème des makers chinois.
**Équivalent occidental :** ARM Trusted Firmware (Arm Holdings), U-Boot (DENX / community), Coreboot (coreboot.org community)
**Maturité :** Actif (★ 12, 25 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/fsbl
---
