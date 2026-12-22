---
## openLuat/LuatOS
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 72/100
**Problème résolu :** Activer les scripts Lua sur les modules cellulaires et Wi-Fi (série Air780, Air8000) et certains MCU pour prototyper rapidement les microprogrammes IoT sans développement C/C++. Abstrait l'hétérogénéité matérielle via des API Lua unifiées couvrant 74 bibliothèques principales et 55 bibliothèques d'extension.
**Comment ça marche :** LuatOS est un noyau d'exécution basé sur Lua 5.3 (source dans le dossier `lua/`) étendu avec plus de 1000 API Lua pour le réseau, GPIO, UART, SPI, ADC et l'intégration cloud (source dans `components/` et `script/`). Le dossier `luat/` contient le framework principal ; `module/` contient les images microprogrammes et les démos pour les lignes de produits Hezhou Air780E (LTE Cat-M/NB-IoT), Air8000 (Wi-Fi + BLE) et Air8101 (MCU). L'outil CLI multiplateforme (luatos-cli) gère le chargement. Les cibles supportées couvrent ARM (MCU Air78x, Air81x) et potentiellement d'autres architectures ; les détails CPU exacts ne sont pas spécifiés dans le README.
**Spécificité chinoise :** Hezhou (合宙通信), fournisseur de modules basé à Shanghai, fournit la série Air780E (modems LTE Cat-M/NB-IoT) et les familles Air8000/Air8101 comme cibles principales. Les couches microprogrammes et API sont adaptées à ces lignes de modules cellulaires et Wi-Fi Hezhou, avec support hérité pour Air724UG (génération antérieure).
**Équivalent occidental :** MicroPython (open source), CircuitPython, Mongoose OS
**Maturité :** Stable (★ 1916 sur Gitee, 540 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/openLuat/LuatOS
---
