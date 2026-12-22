---
## EspressifSystems/esp-box
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 68/100
**Problème résolu :** Fournir un framework firmware et application unifié pour le prototypage et le déploiement d'applications AIoT (assistants vocaux, chatbots IA, contrôleurs Matter, interfaces HMI) sur la famille ESP32-S3. Abstrait les tâches communes comme l'approvisionnement Wi-Fi, la connectivité cloud et la gestion des périphériques.
**Comment ça marche :** ESP-BOX est un framework d'application et une collection d'exemples construits au-dessus d'ESP-IDF (le SDK Espressif). Il s'exécute sur ESP32-S3 (dual-core Xtensa LX7, Wi-Fi 4, Bluetooth 5 LE) dans le matériel de référence ESP32-S3-BOX-3. Le référentiel inclut les images firmware d'usine, les applications d'exemple (voix, chatbot, Matter, USB, HMI) et l'intégration optionnelle avec les plateformes cloud LLM (OpenAI). Le code est principalement en C/C++ avec LVGL pour l'interface utilisateur et utilise les API ESP-IDF standard pour la mise en réseau et les périphériques.
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) conçoit le SoC ESP32-S3 ; ce référentiel est l'implémentation de référence officielle pour les cartes de développement de la série ESP-BOX vendues par Espressif, y compris la ESP32-S3-BOX-3 activement commercialisée.
**Équivalent occidental :** Zephyr RTOS (Linux Foundation), Mbed OS (Arm), RIOT OS (communauté) — tous des frameworks RTOS indépendants de tout fournisseur avec des exemples d'applications et des couches de connectivité cloud. Pour les plateformes mono-fournisseur Wi-Fi+Bluetooth : nRF Connect SDK, STM32Cube avec STM32U5 et piles sans fil (STMicroelectronics)
**Maturité :** Expérimental (★ 62 sur Gitee, 4 forks, mis à jour 2026-06)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-box
---
