---
## openLuat/LuatOS
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 72/100
**Problème résolu :** Fournir un environnement d'exécution et un framework de développement pour scripts Lua destinés aux modules IoT cellulaires, permettant aux développeurs d'écrire la logique métier en Lua au lieu de C, avec des bibliothèques préconstruites pour la mise en réseau, les capteurs et la commande d'appareils.
**Comment ça marche :** LuatOS est une machine virtuelle (VM) basée sur Lua 5.3 (source du code Lua dans le dossier `lua`) étendue avec 74 bibliothèques principales et 55 bibliothèques d'extension (sources dans les dossiers `components` et `script`). Le framework principal (dossier `luat`) gère l'abstraction matérielle ; les modules ciblent les séries Air800x et Air810x de Hezhou (modules cellulaires et MCU avec ARM Cortex-M ou cœurs similaires, détails à confirmer). L'environnement d'exécution compile les scripts Lua en bytecode et les exécute sur la cible ; un simulateur PC permet le développement sans matériel. Les outils comprennent luatos-cli pour la gestion en ligne de commande multiplateforme, et des images de firmware sont fournies par variante de module.
**Spécificité chinoise :** LuatOS est l'environnement d'exécution de Hezhou (合宙通信, Shanghai) pour ses modules cellulaires Air78x et la série MCU Air800x/Air810x ; le framework est étroitement intégré à l'écosystème des modules Hezhou et à la documentation sur docs.openluat.com.
**Équivalent occidental :** MicroPython (open source), Espruino (Gordon Williams), Johnny-Five (Node.js Foundation)
**Maturité :** Stable (★ 1916 sur Gitee, 540 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/openLuat/LuatOS
---
