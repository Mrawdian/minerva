---
## sophgo/osdrv
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Fournir des pilotes en espace noyau pour les SoCs série CV18xx de Sophgo, permettant l'intégration du noyau Linux et l'abstraction matérielle pour les processeurs de vision basés sur les cœurs RISC-V T-Head et ARM Cortex-A53.
**Comment ça marche :** Il s'agit d'un package de pilotes de noyau Linux ciblant les SoCs CV180x/CV181x et SG200x (SG2000/SG2002) de Sophgo. Les pilotes s'exécutent en espace noyau et interfacent avec les composants matériels de ces processeurs hétérogènes qui combinent des cœurs RISC-V C906 T-Head avec des cœurs ARM Cortex-A53. Le langage principal est C. Les dépendances incluent les en-têtes du noyau Linux et la pile firmware/bootloader de Sophgo.
**Spécificité chinoise :** Sophgo (算能科技), une fabless chinoise basée à Pékin, conçoit les SoCs vision CV18xx et SG200x que ce package de pilotes prend en charge. Ces SoCs sont utilisés dans des cartes comme Milk-V Duo et ciblent les applications d'IA en périphérie et de vision embarquée dans l'écosystème des fabricants et industriels chinois.
**Équivalent occidental :** Aucun — aucun équivalent non-chinois identifié
**Maturité :** Actif (★ 11, 21 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/osdrv
---
