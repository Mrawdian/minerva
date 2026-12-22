---
## kendryte/k230_rtos_sdk
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 50/100
**Problème résolu :** Fournir un SDK complet basé sur RTOS et un environnement de développement pour le SoC RISC-V K230, regroupant le noyau temps réel RT-Smart, la chaîne d'outils et l'infrastructure de compilation du micrologiciel pour accélérer le développement d'applications embarquées sur le processeur edge-AI de Canaan.
**Comment ça marche :** Le SDK K230 RTOS intègre le K230 de Canaan (cœurs T-Head C908, accélérateur KPU) avec RT-Smart, un RTOS chinois de RT-Thread. Il fournit un système de compilation basé sur Docker (ou compilation native Ubuntu 20.04/22.04), la génération d'images du micrologiciel et les liaisons CanMV_K230 MicroPython pour le prototypage. Le SDK inclut la chaîne d'outils, la configuration du noyau et les pilotes de périphériques ; les versions quotidiennes et stables sont hébergées sur le serveur de Canaan.
**Spécificité chinoise :** Canaan Inc. (嘉楠科技, Beijing) conçoit la puce K230, un SoC RISC-V edge-AI avec accélérateur KPU intégré ; ce SDK est le cadre de développement officiel pour les clients K230 dans l'écosystème de Canaan.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics)
**Maturité :** Actif (★ 20, 20 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/kendryte/k230_rtos_sdk
---
