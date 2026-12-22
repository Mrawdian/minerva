---
## openLuat/LuatOS
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 72/100
**Problème résolu :** Fournir un environnement d'exécution de scripts basé sur Lua pour les modules cellulaires/Wi-Fi et les microcontrôleurs, permettant le prototypage rapide de microprogrammes IoT sans cycles de compilation C/C++. Hezhou les regroupe avec ses propres modules cellulaires Air78x/Air810x et Wi-Fi.
**Comment ça marche :** LuatOS encapsule Lua 5.3 (modifié par Hezhou) avec ~74 bibliothèques centrales et ~55 bibliothèques d'extension (~1000 API au total) pour le contrôle des appareils, les réseaux et l'abstraction des périphériques. Le framework principal (dossier luat) gère l'ordonnancement des tâches et la dispatch des événements ; le dossier components contient les liaisons Lua pour Wi-Fi, LTE, GPIO, UART, SPI, I2C et le stockage. Cibles supportées : série Air8000/Air8101/Air780E de Hezhou (SoCs cellulaires/Wi-Fi), plus les ports communautaires vers ESP32-C3 (RISC-V) et un simulateur PC. Le système de compilation utilise GitHub Actions ; le flashage via Luatools propriétaire.
**Spécificité chinoise :** Hezhou (fabricant shanghaïen de modules cellulaires) développe et maintient LuatOS comme couche de script native pour son Air780E (module LTE Cat.1 bis) et la série Air8000/Air8101. Le projet cible la pile matérielle propre de Hezhou, bien qu'il supporte également des SoCs tiers comme ESP32-C3.
**Équivalent occidental :** MicroPython (open source), CircuitPython, Arduino
**Maturité :** Stable (★ 1916 sur Gitee, 540 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/openLuat/LuatOS
---
