---
## openLuat/LuatOS [MODIFIÉ]
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 72/100
**Problème résolu :** Fournir un environnement d'exécution Lua et un SDK pour le développement rapide d'applications sur des modules cellulaires et Wi-Fi, permettant aux développeurs d'écrire la logique métier en Lua au lieu de C/C++.
**Comment ça marche :** LuatOS est une machine virtuelle Lua 5.3 (intégrée dans l'environnement d'exécution) étendue avec 74 bibliothèques principales et 55 bibliothèques d'extension totalisant plus de 1000 API. L'infrastructure principale (dossier `luat`) gère l'initialisation et l'ordonnancement ; le dossier `components` contient les liaisons Lua vers les périphériques matériels (GPIO, UART, SPI, I2C, pile cellulaire, Wi-Fi, etc.) ; le dossier `module` contient les projets de microprogramme et de référence pour Hezhou Air780E (LTE Cat.1 bis), série Air8000 (également LTE), MCU Air8101, et cibles tierces incluant ESP32-C3 (RISC-V). Le système de compilation utilise GitHub Actions pour l'automatisation.
**Spécificité chinoise :** Hezhou (合宙通信), un fabricant de modules basé à Shanghai, a conçu LuatOS comme couche de script native pour sa famille de modules LTE Cat.1 bis Air780E et sa série Air8000/Air8101. L'environnement d'exécution est officiellement destiné aux produits cellulaires et MCU propres à Hezhou.
**Équivalent occidental :** MicroPython (open source), CircuitPython, Mongoose OS
**Maturité :** Stable (★ 1922 sur Gitee, 541 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/openLuat/LuatOS
---
