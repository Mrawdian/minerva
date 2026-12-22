---
## sophgo/osdrv
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Fournir des pilotes en espace noyau pour la série de SoC vision CV18xx afin de permettre l'intégration avec les systèmes basés sur Linux. Les pilotes abstraient le contrôle matériel, la gestion de la mémoire et l'accès aux périphériques pour les applications ciblant les processeurs vision RISC-V et ARM de Sophgo.
**Comment ça marche :** Il s'agit d'un ensemble de pilotes de noyau Linux pour les SoC vision CV180x et CV181x de Sophgo (et dérivés SG200x). Écrit en C, il implémente des pilotes de périphériques pour les sous-systèmes et périphériques principaux, exposant les capacités matérielles via des interfaces noyau Linux (/dev, sysfs ou APIs standards du noyau Linux). Les composants CV18xx utilisent des cœurs RISC-V T-Head C906 avec support optionnel ARM Cortex-A53 ; les pilotes gèrent l'initialisation spécifique au SoC, la gestion de l'horloge/énergie et le contrôle E/S requis pour le traitement multimédia et l'intégration de capteurs sur les cartes Milk-V Duo et similaires.
**Spécificité chinoise :** Sophgo (Beijing, sans fonderie) a conçu la famille CV180x/CV181x/SG200x comme processeurs vision en périphérie construits sur des cœurs RISC-V T-Head. Ces SoC sont utilisés dans les cartes Milk-V Duo et autres appareils IoT/IA en périphérie chinois ; ce référentiel de pilotes fournit la couche d'intégration du noyau Linux que ces plates-formes requièrent.
**Équivalent occidental :** Arbres de pilotes de noyau Linux pour des familles de SoC, par exemple pilotes pour Raspberry Pi ou cartes ARM/RISC-V similaires ; pilotes de noyau NXP i.MX
**Maturité :** Actif (★ 11, 21 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/osdrv
---
