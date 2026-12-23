---
## openLuat/LuatOS [MODIFIÉ]
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 72/100
**Problème résolu :** Fournir un environnement d'exécution Lua et un cadre de développement pour les modules cellulaires/Wi-Fi et MCU, permettant aux développeurs d'écrire la logique métier en Lua au lieu de C/C++ et de la déployer sur des modules propriétaires Hezhou de la série Air ou des plateformes tiers supportées.
**Comment ça marche :** LuatOS est une machine virtuelle (VM) basée sur Lua 5.3 (source du code en /lua, optimisée par Hezhou) encapsulée dans un cadre central (/luat) qui expose 74 bibliothèques principales, 55 bibliothèques d'extension et plus de 1000 API par le biais de liaisons Lua. Le moteur d'exécution supporte les modules cellulaires Hezhou (Air780E LTE Cat.1 bis, série Air8000/Air8101) et peut s'exécuter sur des MCU ARM (via BSP dans /module), un simulateur PC et des cibles tiers comme ESP32-C3 (RISC-V). Les composants (/components) fournissent le micrologiciel, les pilotes de périphérique et les projets de démonstration ; un outil CLI multiplateforme (luatos-cli) gère le flashage et le développement.
**Spécificité chinoise :** Hezhou (合宙通信), fabricant shanghaïen de modules cellulaires et Wi-Fi, développe et maintient LuatOS comme cadre de script principal. Le moteur d'exécution est spécifiquement optimisé pour l'Air780E de Hezhou (module LTE Cat.1 bis) et la série MCU Air8000/Air8101, avec le micrologiciel et les conceptions de référence inclus dans le référentiel.
**Équivalent occidental :** MicroPython (open source), CircuitPython, Espruino
**Maturité :** Stable (★ 1916 sur Gitee, 540 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/openLuat/LuatOS
---
