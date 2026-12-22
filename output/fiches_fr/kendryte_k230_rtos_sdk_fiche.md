---
## kendryte/k230_rtos_sdk
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 50/100
**Problème résolu :** Fournir un SDK complet pour le SoC Kendryte K230 basé sur RT-Smart RTOS, permettant aux développeurs de construire des applications embarquées avec support MicroPython intégré pour le prototypage rapide sans dépendances envers des chaînes d'outils propriétaires.
**Comment ça marche :** Le SDK regroupe RT-Smart (un OS temps réel), les pilotes du SoC K230, l'infrastructure de compilation (basée sur Docker ou Ubuntu 20.04/22.04 natif), et MicroPython via l'application de référence CanMV_K230. La sortie de compilation est une image disque compressée en gzip (RtSmart_*.img.gz) pour flashage via dd (Linux) ou outils Windows propriétaires. La boîte à outils inclut la chaîne d'outils compilateur, les composants BSP et la documentation pour la compilation de firmware personnalisé.
**Spécificité chinoise :** Développé par Kendryte (嘉楠), un fabricant chinois de puces IA ayant son siège à Pékin. K230 est le SoC propriétaire de Kendryte ; le projet couple étroitement le portage RTOS et le SDK spécifiquement à cette architecture, avec le support technique canalisé via la communauté de développeurs de Kendryte (kendryte.com).
**Équivalent occidental :** Zephyr SDK (Linux Foundation), ESP-IDF (Espressif), NuttX avec BSP fournisseur
**Maturité :** Actif (★ 20, 20 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/kendryte/k230_rtos_sdk
---
