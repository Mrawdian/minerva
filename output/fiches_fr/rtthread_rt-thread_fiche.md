---
## rtthread/rt-thread
**Type :** RTOS
**Domaine :** Embarqué
**Score de pertinence :** 100/100
**Problème résolu :** Fournir un système d'exploitation temps réel scalable et open-source pour MCU à ressources limitées (ARM Cortex-M0 avec 3 KB Flash, 1,2 KB RAM) jusqu'aux systèmes ARM Cortex-A multi-cœurs 64 bits et RISC-V, avec une conception de noyau unifiée et des couches de composants standardisées (système de fichiers, réseautage, framework de périphériques).
**Comment ça marche :** RT-Thread est un RTOS monolithique en langage C avec une architecture en couches : un noyau multithreading préemptif (threads, sémaphores, boîtes aux lettres, files de messages, minuteurs, gestion mémoire), une couche de composants (CLI FinSH, système de fichiers virtuel, framework de périphériques, pile réseau), et un écosystème de paquets (450+ modules logiciels réutilisables). Les ports BSP et libcpu supportent les cœurs ARM Cortex-M/R/A, MIPS32/64 et RISC-V. Se compile avec les chaînes d'outils GCC, Keil et IAR. Le projet inclut à la fois une variante Nano (3 KB Flash minimum) pour microcontrôleurs et une variante complète pour appareils IoT riches en ressources.
**Spécificité chinoise :** RT-Thread (睿赛德科技, Real-Thread Shanghai) est le RTOS open-source de référence chinois (depuis 2006, licencié Apache-2.0) et cible tous les principaux fournisseurs de MCU chinois : GigaDevice GD32, WCH CH32, MCU RISC-V HPMicro, Bouffalo Lab, Allwinner et Loongson, aux côtés de plates-formes occidentales (STM32, NXP). Le projet est maintenu sur GitHub ; le dépôt Gitee est un miroir.
**Équivalent occidental :** FreeRTOS (Amazon), Zephyr (Fondation Linux), NuttX (Apache Software Foundation)
**Maturité :** Stable (★ 5600 sur Gitee, 2278 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/rtthread/rt-thread
---
