---
## rtthread/rt-thread
**Type :** RTOS
**Domaine :** Embarqué
**Score de pertinence :** 100/100
**Problème résolu :** Fournir un RTOS open-source scalable pour MCUs à ressources limitées (3 KB Flash, 1,2 KB RAM minimum) jusqu'aux systèmes ARM 64-bit multi-cœurs et RISC-V, avec architecture de noyau unifiée et APIs standardisées (POSIX, CMSIS) sur toutes les cibles supportées.
**Comment ça marche :** RT-Thread est un noyau RTOS en langage C avec architecture en couches : noyau (threading, ordonnancement, primitives de synchronisation, gestion mémoire, minuteurs), libcpu/BSP (démarrage spécifique au CPU et pilotes périphériques), et composants modulaires (VFS, FinSH CLI, frameworks réseau, frameworks périphériques). Il supporte ARM Cortex-M0/M3/M4/M7, ARM Cortex-A (64-bit multi-cœurs), MIPS32/64, et cibles RISC-V via BSPs par fournisseur. La version standard inclut un gestionnaire de paquets ; la version Nano est un noyau minimal pour contraintes extrêmes de ressources. Compilable avec GCC, Keil, IAR.
**Spécificité chinoise :** RT-Thread (睿赛德科技, Shanghai Real-Thread) est un RTOS open-source basé à Shanghai lancé en 2006. L'écosystème inclut des BSPs natifs pour les fournisseurs de MCUs chinois : GigaDevice GD32, WCH CH32, HPMicro MCUs RISC-V, Bouffalo Lab, Allwinner, et Loongson ; Espressif ESP32 est également supporté.
**Équivalent occidental :** Zephyr (Linux Foundation), FreeRTOS (Amazon), ThreadX
**Maturité :** Stable (★ 5600 sur Gitee, 2278 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/rtthread/rt-thread
---
