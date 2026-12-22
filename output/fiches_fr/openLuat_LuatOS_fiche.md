---
## openLuat/LuatOS
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 72/100
**Problème résolu :** Activer les scripts Lua pour le prototypage rapide et le développement sur les modules IoT cellulaires (Air780E, série Air8000) et MCUs, réduisant le time-to-market du firmware via un scripting haut niveau au lieu du C.
**Comment ça marche :** LuatOS encapsule la VM Lua 5.3 avec 74 bibliothèques principales et 55 bibliothèques d'extension (1000+ APIs au total) ciblant les modules cellulaires de Hezhou (Air780E, Air8000, série Air8101) et des SoCs tiers sélectionnés (p.ex. ESP32-C3/S3). Le runtime est écrit en C ; les scripts utilisateur sont en Lua. Le référentiel inclut les composants (extensions C), la source de la VM Lua, le code du framework principal, les images firmware des modules et un simulateur PC. Le système de compilation utilise GitHub Actions ; les développeurs flashent les modules via luatos-cli et programment en Lua.
**Spécificité chinoise :** Hezhou (合宙通信, Shanghai) fabrique la série de modules cellulaires Air780E (LTE Cat-1, retour 2G) et les lignes MCU Air8000/Air8101 qui constituent les cibles principales ; LuatOS est le runtime de scripting officiel de Hezhou pour ces produits.
**Équivalent occidental :** MicroPython (Damien George), CircuitPython (Adafruit), Mongoose OS (Cesanta)
**Maturité :** Stable (★ 1916 sur Gitee, 540 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/openLuat/LuatOS
---
