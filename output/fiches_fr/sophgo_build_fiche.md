---
## sophgo/build
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 56/100
**Problème résolu :** Fournir la configuration de compilation et l'infrastructure de compilation pour le SoC série CV18xx (une famille de processeurs vision/multimédia de Sophgo). Les développeurs ont besoin d'un système de compilation standardisé pour compiler le bootloader, le noyau, les pilotes et les applications ciblant cette puce.
**Comment ça marche :** Un dépôt de configuration de compilation (contenant probablement des fragments Makefile, les paramètres du compilateur croisé et les définitions du device tree) pour la gamme de SoC CV18xx de Sophgo. La langue principale est l'anglais ; les dépendances exactes et l'architecture ne sont pas documentées dans le README accessible. Le contenu typique comprendrait : configuration de la chaîne d'outils, correctifs noyau/U-Boot, modèles rootfs et scripts de compilation pour Linux embarqué sur les cibles CV18xx.
**Spécificité chinoise :** Sophgo est une entreprise chinoise de semi-conducteurs sans usine spécialisée dans les puces d'IA et de traitement vidéo (CV18xx est sa ligne de processeur tensor/vision). Ce dépôt est l'infrastructure de compilation officielle maintenue par Sophgo pour son écosystème de SoC.
**Équivalent occidental :** Xilinx Vivado/Petalinux (Xilinx/AMD), TI Processor SDK (Texas Instruments), NXP i.MX BSP (NXP)
**Maturité :** Actif (★ 4, 20 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/build
---
