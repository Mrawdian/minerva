---
## rtthread/rt-thread [MODIFIÉ]
**Type :** RTOS
**Domaine :** Embarqué
**Score de pertinence :** 100/100
**Problème résolu :** Fournit un système d'exploitation temps réel évolutif pour les systèmes embarqués à ressources limitées (minimum 1,2 KB RAM, 3 KB Flash) via une architecture de noyau modulaire, éliminant le besoin de licences RTOS propriétaires tout en maintenant le support sur les architectures ARM Cortex-M0 à Cortex-A et MIPS.
**Comment ça marche :** RT-Thread se compose de trois couches : un noyau de multithreading préemptif écrit en C avec primitives (sémaphore, boîte aux lettres, file de messages, gestion de la mémoire, minuteur) ; une couche de composants fournissant des systèmes de fichiers virtuels, CLI FinSH, cadres réseau et abstraction de périphériques ; et un écosystème de paquets optionnel (450+ paquets) installable via des outils de gestion en ligne. Supporte les chaînes d'outils GCC, Keil et IAR. Les cibles démontrées incluent STM32F103 et les familles SoC ARM/MIPS plus larges.
**Spécificité chinoise :** Hébergé sur Gitee/GitHub par rtthread ; pas de spécificité chinoise particulière au-delà de l'auteur. Le projet est communautaire et indépendant du matériel, sans liens documentés avec HiSilicon, Rockchip, Espressif ou d'autres fabricants de puces chinois, ni conformité aux normes chinoises.
**Équivalent occidental :** FreeRTOS (Amazon), Zephyr (Linux Foundation), RIOT OS
**Maturité :** Stable (★ 5600, 2279 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/rtthread/rt-thread
---
