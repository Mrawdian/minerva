---
## sophgo/osdrv
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Fournir des pilotes en espace noyau pour les SoC de la série CV18xx, permettant l'intégration du noyau Linux et l'abstraction matérielle pour le traitement multimédia et le contrôle des périphériques sur les processeurs RISC-V de Sophgo.
**Comment ça marche :** Le projet est un module de pilote noyau Linux ciblant les SoC CV18xx (architecture RISC-V). Il implémente des interfaces en espace noyau pour les périphériques matériels et les sous-systèmes spécifiques à la famille CV18xx. Écrit en C, il s'intègre au système de compilation du noyau Linux et expose les capacités matérielles par des interfaces de pilote noyau standard (/dev, sysfs, ioctl). Aucune dépendance majeure de tiers au-delà des en-têtes du noyau Linux pour l'architecture cible.
**Spécificité chinoise :** Hébergé sur Gitee par Sophgo, une entreprise chinoise de semi-conducteurs spécialisée dans les processeurs RISC-V et les accélérateurs IA. La série CV18xx est la ligne de SoC propriétaire de Sophgo pour l'informatique périphérique et les applications multimédia. Ce projet est le support de pilote noyau officiel pour la plateforme matérielle propre de Sophgo.
**Équivalent occidental :** Modules de pilote noyau Linux pour SoC ARM (par ex., BSP Rockchip RK3399, pilotes noyau Qualcomm Snapdragon), pilotes noyau Allwinner A64
**Maturité :** Actif (★ 11, 21 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/osdrv
---
