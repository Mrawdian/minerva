---
## bouffalolab/bl_iot_sdk
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 67/100
**Problème résolu :** Fournit un SDK IoT léger optimisé pour le développement BLE et Zigbee sur les SoCs Bouffalo Lab BL702/BL706/BL702L/BL704L avec des budgets RAM limités, réduisant le besoin d'outils propriétaires de fournisseur et permettant le développement d'applications open-source sur ces MCUs spécifiques.
**Comment ça marche :** Écrit principalement en C, le SDK inclut une pile BLE, un composant Zigbee (réstreint par NDA), un intergiciel VFS, un support de l'arborescence des appareils, des utilitaires de journalisation et des applications d'exemple pour BLE, BLE Mesh et Ethernet OTA. Il cible les MCUs de la série BL702 et fournit une abstraction au niveau BSP avec documentation de référence matérielle, configuration du cache flash et support du débogage; les dépendances principales sont les pilotes de chipset Bouffalo Lab et les périphériques MCU ARM Cortex-M.
**Spécificité chinoise :** Maintenu par Bouffalo Lab (上海芯影科技), une entreprise de semi-conducteurs chinoise spécialisée dans les SoCs BLE/WiFi/Zigbee basse consommation; le SDK est étroitement couplé à leur famille de chipset propriétaire BL702/BL706, qui cible les marchés IoT et domotiques chinois sensibles aux coûts.
**Équivalent occidental :** Zephyr RTOS (Linux Foundation; support MCU plus large), nRF5 SDK (Nordic; orienté BLE mais propriétaire), TI SimpleLink SDK (Texas Instruments; architecture en couches similaire)
**Maturité :** Actif (★ 295, 183 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/bl_iot_sdk
---
