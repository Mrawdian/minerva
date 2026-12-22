---
## sophgo/fsbl
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 61/100
**Problème résolu :** Fournir un First Stage Boot Loader (FSBL) qui agit comme ATF BL2 pour les SoCs de la série CV18xx de Sophgo, en permettant la séquence initiale de chargement du microprogramme sur ces processeurs de vision.
**Comment ça marche :** FSBL est un bootloader bare-metal écrit en C/assembleur qui initialise le matériel et charge l'étape suivante (ATF BL2) sur les SoCs CV18xx. Les variantes CV180x et CV181x sont construites sur des cœurs RISC-V T-Head C906, tandis que les variantes SG200x incluent également des cœurs ARM Cortex-A53. Le projet s'intègre à l'initialisation des SoCs et à la gestion mémoire de Sophgo, sans dépendances externes listées au-delà des chaînes d'outils de compilation pour les cibles RISC-V et ARM.
**Spécificité chinoise :** Sophgo (算能科技), une entreprise fabless basée à Pékin, conçoit les SoCs de vision CV180x/CV181x/SG200x que ce bootloader cible. Ces puces sont utilisées dans des cartes comme Milk-V Duo et servent la gamme de produits d'IA et de vision en périphérie de Sophgo.
**Équivalent occidental :** Aucun — aucun projet non chinois comparable n'a été identifié
**Maturité :** Actif (★ 12, 25 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/fsbl
---
