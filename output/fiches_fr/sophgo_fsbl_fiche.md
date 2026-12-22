---
## sophgo/fsbl
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 61/100
**Problème résolu :** Fournir un First Stage Boot Loader (FSBL) qui agit comme ATF BL2 pour les SoCs de la série CV18xx de Sophgo, permettant la séquence de démarrage avant les étapes de firmware de niveau supérieur.
**Comment ça marche :** FSBL est un bootloader minimal écrit en C/assembleur pour les SoCs CV18xx (qui utilisent des cœurs RISC-V T-Head C906 et ARM Cortex-A53). Il initialise le matériel, charge et exécute l'étape de démarrage suivante (BL3), et gère l'horloge précoce et la configuration de la mémoire. Le dépôt contient le code source du bootloader, les scripts de compilation et l'intégration à l'écosystème firmware de Sophgo.
**Spécificité chinoise :** Sophgo (算能科技), une entreprise de puces sans fonderie basée à Shanghai, conçoit les SoCs de vision CV18xx / SG200x ciblés par ce bootloader ; ces SoCs sont construits sur l'architecture RISC-V T-Head C906 et sont utilisés dans des cartes open-source telles que Milk-V Duo.
**Équivalent occidental :** U-Boot (Denx), Das U-Boot community, Arm Trusted Firmware (Arm Holdings)
**Maturité :** Actif (★ 12, 25 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/fsbl
---
