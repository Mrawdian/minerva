---
## sophgo/fsbl
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 61/100
**Problème résolu :** Fournir une implémentation de First Stage Boot Loader (FSBL) pour les SoCs de la série CV18xx agissant comme ATF BL2, permettant le démarrage de Linux et d'autres systèmes d'exploitation sur ces processeurs Sophgo sans dépendre de binaires de bootloader propriétaires.
**Comment ça marche :** FSBL est un bootloader bare-metal écrit en C et en assembleur qui initialise le CPU, la mémoire et les horloges, puis charge et transfère le contrôle à l'étape ATF (Arm Trusted Firmware) BL2. Il s'exécute sur les SoCs CV18xx (processeurs RISC-V ou Arm de Sophgo) et crée un pont entre la réinitialisation matérielle et l'exécution du micrologiciel sécurisé. Aucune dépendance d'OS externe; compilé avec des chaînes d'outils standard (GCC pour RISC-V ou Arm).
**Spécificité chinoise :** Hébergé sur Gitee par Sophgo, une entreprise chinoise de semi-conducteurs spécialisée dans les accélérateurs d'IA et les SoCs. La série CV18xx est la ligne de processeurs propriétaires de Sophgo destinée aux applications d'IA en bordure de réseau et multimédia; ce FSBL est le bootloader de référence pour l'écosystème de Sophgo.
**Équivalent occidental :** U-Boot (Denx), Das U-Boot, implémentations de référence Arm Trusted Firmware BL2 pour d'autres SoCs ARM
**Maturité :** Actif (★ 12, 25 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/fsbl
---
