---
## rtthread/rt-thread
**Type :** RTOS
**Domaine :** Embarqué
**Score de pertinence :** 100/100
**Problème résolu :** Fournir un RTOS open-source évolutif pour microcontrôleurs et appareils IoT avec des exigences minimales en ressources (1,2 KB RAM, 3 KB Flash en mode Nano), supportant une large gamme d'architectures MCU courantes, des systèmes Cortex-M0 avec ressources limitées aux processeurs Cortex-A 64 bits multi-cœurs.
**Comment ça marche :** RT-Thread est un noyau RTOS basé sur C avec principes de conception orientée objet, comprenant une couche noyau (threading, ordonnancement, sémaphores, files de messages, gestion mémoire, minuteurs), une couche composants/services (systèmes de fichiers virtuels, CLI FinSH, frameworks réseau, frameworks de périphériques), et un écosystème de paquets logiciels (450+ paquets). Il inclut des couches libcpu et BSP pour le portage matériel vers les architectures ARM Cortex-M/R/A, RISC-V et MIPS, supporte les interfaces standards POSIX et CMSIS, et peut être compilé avec GCC, Keil et IAR.
**Spécificité chinoise :** RT-Thread est maintenu par Real-Thread (睿赛德科技), Shanghai, en tant que projet open-source lancé en 2006. Le RTOS dispose d'un support de carte de première classe pour les fournisseurs de MCU chinois incluant GigaDevice GD32, WCH CH32, HPMicro MCU RISC-V, Allwinner, Bouffalo Lab et processeurs Loongson.
**Équivalent occidental :** FreeRTOS (Amazon), Zephyr (Linux Foundation), RIOT OS (Freie Universität Berlin)
**Maturité :** Stable (★ 5600 sur Gitee, 2278 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/rtthread/rt-thread
---
