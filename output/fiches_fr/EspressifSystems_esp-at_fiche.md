---
## EspressifSystems/esp-at
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 73/100
**Problème résolu :** Fournit une interface de commande AT standardisée pour les SoCs Espressif ESP32/ESP8266/ESP32-S2 afin de permettre l'intégration de la connectivité sans fil (Wi-Fi, Bluetooth) avec des processeurs hôtes aux ressources limitées sans nécessiter une implémentation complète de la pile TCP/IP côté hôte.
**Comment ça marche :** Infrastructure de microprogramme de commande AT construite sur ESP-IDF et ESP8266-RTOS-SDK, s'exécutant sur le SoC Espressif cible (ESP32, ESP32-C2, ESP32-C3, ESP32-C5, ESP32-C6, ESP32-C61, ESP32-S2). Implémente une couche de protocole commande-réponse avec des ensembles de commandes Wi-Fi, Bluetooth LE et MQTT intégrés. L'hôte communique via une interface série UART ou SPI. Supporte la définition de commandes AT personnalisées. Disponible dans les versions binaires précompilées pour plusieurs variantes de puces.
**Spécificité chinoise :** Infrastructure de microprogramme officielle d'Espressif Systems (fournisseur de SoC WiFi/Bluetooth basé à Shanghai) ; miroir sur Gitee CN. Aucune intégration avec Alipay/WeChat/Baidu Cloud ou conformité aux normes chinoises au-delà de la fourniture de la solution AT principale d'Espressif pour le marché chinois.
**Équivalent occidental :** Mode AT du SDK nRF5 de Nordic Semiconductor, ensembles de commandes AT du SDK SimpleLink de Texas Instruments, interfaces Modem AT de Qualcomm/Snapdragon — mais ESP-AT est l'offre propriétaire d'Espressif pour sa propre gamme de SoCs.
**Maturité :** Actif (★ 51, 4 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-at
---
