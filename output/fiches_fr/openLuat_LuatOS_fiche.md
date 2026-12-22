---
## openLuat/LuatOS [MODIFIÉ]
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 72/100
**Problème résolu :** Activer le développement rapide de firmware pour appareils IoT via scripts Lua sur les modules cellulaires de Hezhou (séries Air8000/Air8101/Air780E), en évitant les SDK propriétaires basés sur C tout en supportant l'intégration cellulaire, des périphériques et des capteurs par le biais de plus de 1000 API.
**Comment ça marche :** LuatOS encapsule la VM Lua 5.3 (optimisée par Hezhou) avec 74 bibliothèques principales et 55 bibliothèques d'extension écrites en C. Le framework principal (dossier `luat/`) gère la planification des tâches, l'abstraction matérielle et l'intégration des modules. Les cibles supportées sont les SoC ARM propriétaires de Hezhou : Air8000/Air8101 (variantes SoC) et la série Air780E (modules cellulaires). Le système de construction utilise GitHub Actions ; le flashage via la chaîne d'outils luatos-cli ; les dossiers BSP par chipset contiennent le firmware, les démos et les modèles de projets.
**Spécificité chinoise :** OpenLuat est l'initiative open-source officielle de Hezhou (合宙) pour son écosystème de modules cellulaires ; Hezhou fabrique les séries Air8000, Air8101 et Air780E largement déployées dans les applications IoT industrielles chinoises et les applications IoT 4G/5G. Aucune conformité à des normes externes mentionnée ; l'intégration est verrouillée au fournisseur sur le firmware des modules de Hezhou et la chaîne d'outils.
**Équivalent occidental :** MicroPython (Damien George), Lua RTOS (Jaume Olivé), ESP-IDF avec liaisons Lua (Espressif)
**Maturité :** Stable (★ 1916, 540 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/openLuat/LuatOS
---
