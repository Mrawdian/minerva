---
## bouffalolab/zigpy-blz
**Type :** Library
**Domaine :** IoT
**Score de pertinence :** 51/100
**Problème résolu :** Intégrer les radios Zigbee BLZ de Bouffalo Lab avec la pile Python zigpy pour permettre la communication des appareils Zigbee et le support de ZHA (Zigbee Home Automation) de Home Assistant en utilisant le matériel BLZ.
**Comment ça marche :** zigpy-blz est une bibliothèque Python qui encapsule les radios Zigbee de Bouffalo Lab et les expose à zigpy, une pile Zigbee open-source. Elle implémente le protocole série Zigbee de Bouffalo (BZSP) pour communiquer avec le firmware radio BLZ sur les MCU RISC-V (série BL702/BL704/BL706). La bibliothèque s'intègre avec le composant ZHA de Home Assistant via un adaptateur ZHA personnalisé ou en tant que module pip installable autonome ; une couverture de test via pytest est incluse.
**Spécificité chinoise :** Bouffalo Lab (博流智能), une entreprise fabless indépendante basée à Nankin, conçoit des MCU sans fil RISC-V incluant les chipsets Zigbee + BLE de la série BL702/BL704/BL706 que cette bibliothèque cible. Ce projet permet à ces radios BLZ de fonctionner dans les piles domotiques comme Home Assistant.
**Équivalent occidental :** bellows (projet zigpy, pour les radios Silicon Labs), zigpy-znp (projet zigpy, pour les radios Texas Instruments)
**Maturité :** Actif (★ 8, 5 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/zigpy-blz
---
