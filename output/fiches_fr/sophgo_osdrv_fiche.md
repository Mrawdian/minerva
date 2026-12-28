---
## sophgo/osdrv [MODIFIÉ]
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Fournir des pilotes en mode noyau pour la famille de SoC vision CV18xx de Sophgo, permettant à Linux de gérer les périphériques et l'accélération matérielle sur des cartes comme Milk-V Duo (qui associent des cœurs RISC-V et ARM).
**Comment ça marche :** Pilotes de noyau Linux écrits en C ciblant les SoC CV180x/CV181x/SG200x de Sophgo, qui intègrent les cœurs RISC-V C906 T-Head et les processeurs ARM Cortex-A53. Le dépôt fournit les pilotes de périphériques de bas niveau (cartographie mémoire, horloge, sous-systèmes E/S) requis par le noyau Linux pour interagir avec les périphériques SoC et les accélérateurs. Se compile en tant que module noyau ou intégré dans l'image du noyau pour les cartes basées sur CV18xx.
**Spécificité chinoise :** Sophgo (Beijing) est une société de conception de puces sans fonderie qui conçoit les SoC vision CV18xx/SG200x utilisés dans les cartes Milk-V Duo ; ces SoC combinent les cœurs RISC-V T-Head avec les contextes d'exécution ARM. Ce dépôt de pilotes est une infrastructure essentielle pour le support Linux sur les modules de calcul open-hardware de Sophgo.
**Équivalent occidental :** Xilinx Zynq Linux BSP, Altera SoC EDS, pilotes de noyau Linux Raspberry Pi (Raspberry Pi Foundation) — aucun n'est un équivalent exact car CV18xx est une famille spécifique de SoC vision (Raspberry Pi), mais ceux-ci représentent des pilotes de noyau fournis par le fournisseur similaires pour les SoC hétérogènes
**Maturité :** Actif (★ 11, 21 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/osdrv
---
