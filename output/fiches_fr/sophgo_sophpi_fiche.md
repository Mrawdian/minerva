---
## sophgo/sophpi
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 78/100
**Problème résolu :** Fournir un BSP unifié (bootloader, noyau, pilotes, système de construction) pour les SoC de vision CV180x/CV181x/SG200x de Sophgo sur plusieurs serveurs de stockage (SPI-NOR, SPI-NAND, eMMC) et choix de systèmes d'exploitation (Linux, RT-Thread, AliOS).
**Comment ça marche :** Le SDK regroupe le bootloader U-Boot, le noyau Linux 5.10, le noyau RTOS RT-Thread et AliOS (système d'exploitation IoT d'Aliyun) ainsi que les pilotes de périphériques pour capteurs (entrées caméra : GC2093, SC035HGS, OV OS08C10, etc.), stockage (contrôleurs flash, configuration DDR3), panneaux d'affichage (protocoles BT656, RGB) et modules Wi-Fi (AIC8800). Le système de construction utilise la configuration basée sur shell (defconfig, envsetup_soc.sh) et supporte à la fois glibc et musl libc. Les processeurs cibles sont RISC-V (noyaux T-Head C906 dans CV180x/CV181x/SG200x) avec Cortex-A53 ARM optionnel dans SG2000/SG2002.
**Spécificité chinoise :** Sophgo (算能科技), une entreprise de conception de puces fabless basée à Pékin, conçoit les familles de SoC CV180x/CV181x/SG200x. Ce référentiel est le SDK officiel pour ces processeurs de vision ; il s'intègre à AliOS d'Alibaba et supporte les capteurs et composants chinois (Etron, NAND GigaDevice, SPI-NAND XinCun).
**Équivalent occidental :** Plateforme Xilinx Vitis Embedded (Xilinx/AMD), Processeur SDK TI (Texas Instruments), Plateforme Altera Quartus (Intel Altera)
**Maturité :** Actif (★ 61, 35 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/sophpi
---
