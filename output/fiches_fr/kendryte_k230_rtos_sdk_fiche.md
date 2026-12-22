---
## kendryte/k230_rtos_sdk
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 50/100
**Problème résolu :** Fournit un SDK complet et une chaîne d'outils pour construire des applications embarquées sur le SoC K230 (cœur RISC-V T-Head C908 avec accélérateur KPU) utilisant RT-Smart RTOS, incluant des images firmware de build quotidiens et stables, une documentation de compilation, et une couche d'intégration MicroPython pour le prototypage rapide.
**Comment ça marche :** Le SDK est construit autour de RT-Smart, un OS microkernel temps réel, ciblant le SoC K230 avec cœurs RISC-V T-Head C908 duaux et KPU intégré (unité de traitement neuronal). Le développement est supporté via deux méthodes de compilation : environnement de build basé Docker (recommandé pour la reproductibilité) et Ubuntu natif 20.04/22.04 LTS. Le projet CanMV_K230 fournit des liaisons MicroPython pour simplifier l'évaluation matérielle. Des images pré-compilées sont disponibles à partir des builds quotidiens et des releases stables ; le flashage est effectué via dd (Linux) ou les outils du fabricant (Windows).
**Spécificité chinoise :** Canaan Inc. (嘉楠科技) développe le SoC K230 combinant les cœurs RISC-V T-Head avec son propre accélérateur KPU pour l'inférence IA en périphérie. Le SDK est étroitement couplé à RT-Smart, le RTOS chinois de Shanghai, et intègre l'écosystème du compilateur nncase de Canaan pour le KPU.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturité :** Actif (★ 20, 20 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/kendryte/k230_rtos_sdk
---
