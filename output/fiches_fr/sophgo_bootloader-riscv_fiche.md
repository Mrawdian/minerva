---
## sophgo/bootloader-riscv
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 46/100
**Problème résolu :** Amorcer et initialiser les SoC basés sur RISC-V en fournissant un firmware de chargeur de démarrage qui gère le démarrage du CPU, l'initialisation de la mémoire et le transfert vers le système d'exploitation principal ou l'application.
**Comment ça marche :** Chargeur de démarrage RISC-V écrit dans un mélange d'assembleur (pour l'initialisation bas niveau) et C. Cible probablement les processeurs basés sur RISC-V de SOPHGO. Effectue des tâches telles que la configuration du mode de privilège, la configuration du gestionnaire de pièges, l'initialisation du contrôleur mémoire et le chargement de l'arborescence des périphériques avant de sauter au point d'entrée du noyau ou du système d'exploitation.
**Spécificité chinoise :** SOPHGO est une entreprise chinoise de semi-conducteurs spécialisée dans les accélérateurs d'IA et les SoC RISC-V. Ce chargeur de démarrage fait partie de leur écosystème pour déployer des systèmes RISC-V dans leur gamme de produits.
**Équivalent occidental :** OpenSBI (RISC-V Foundation), U-Boot (chargeur de démarrage utilisé sur plusieurs architectures, y compris RISC-V)
**Maturité :** Actif (★ 26, 45 forks, mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/bootloader-riscv
---
