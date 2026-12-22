---
## sophgo/osdrv
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Fournit des pilotes en mode noyau pour les SoC de la série CV18xx, permettant la prise en charge du noyau Linux pour les processeurs de vision de Sophgo utilisés dans les applications embarquées et les cartes de développement.
**Comment ça marche :** Pilotes de noyau Linux écrits en C ciblant les SoC de vision CV18xx de Sophgo (qui intègrent des cœurs RISC-V T-Head C906 et des processeurs ARM Cortex-A53). Le dépôt fournit l'abstraction matérielle au niveau du noyau pour les périphériques, la gestion de la mémoire et le contrôle des appareils sur ces plates-formes. Les dépendances probables incluent le système de compilation du noyau Linux et la chaîne d'outils de Sophgo.
**Spécificité chinoise :** Sophgo (算能科技) est une fabless de semiconducteurs chinoise qui conçoit des SoC de vision CV18xx, qui sont intégrés dans les cartes de développement Milk-V Duo et d'autres produits de vision embarquée.
**Équivalent occidental :** BSP Xilinx Yocto (Xilinx), fork du noyau Linux Raspberry Pi (Raspberry Pi Foundation), noyau Linux TI (Texas Instruments)
**Maturité :** Actif (★ 11, 21 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/osdrv
---
