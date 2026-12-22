---
## sophgo/sophpi
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 78/100
**Problème résolu :** Fournir un BSP et un SDK unifiés pour la famille de SoC vision Sophgo CV18xx/SG200x, regroupant le noyau Linux, le chargeur d'amorçage U-Boot, les portages RT-Thread RTOS, les pilotes de capteurs/panneaux et les bibliothèques d'inférence IA (tdl_sdk) pour accélérer le développement d'applications de vision embarquée.
**Comment ça marche :** Le référentiel intègre un portage du noyau Linux 5.10, U-Boot, RT-Thread RTOS (via la branche cvi_rtt) et le SDK TDL (inférence) de Sophgo. Il prend en charge plusieurs configurations de cartes (cv180zb, cv1900b, cv1842cp, cv1811ha, cv1815j, cv1815k) avec différents serveurs de stockage (SPI-NOR, SPI-NAND, eMMC). Le système de compilation utilise des scripts shell (envsetup_soc.sh, defconfig) et inclut des pilotes de capteurs (GC2053, GC2093, SC035HGS, SC231HAI, OV OS08C10, etc.), des pilotes de panneaux et des modules USB/Wi-Fi (AIC8800). Les langages principaux sont C et shell ; il référence également les chemins de compilation AliOS (cvi_alios).
**Spécificité chinoise :** Sophgo (算能科技) est une fabless chinoise fournissant des SDK pour sa famille de SoC vision basés sur RISC-V CV180x/CV181x/SG200x (contenant des cœurs T-Head C906 et optionnellement des cœurs ARM Cortex-A53). Le référentiel cible les cas d'usage de vision embarquée courants sur les marchés IoT chinois (sonnettes intelligentes, caméras de surveillance) et intègre des fabricants de capteurs chinois (CVSENS, Etron, GigaDevice pour la mémoire).
**Équivalent occidental :** Xilinx Vitis Embedded Platform (Xilinx), ARM Ecosystem FVP (Arm Holdings), Yocto/OpenEmbedded (Linux Foundation)
**Maturité :** Actif (★ 61, 35 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/sophpi
---
