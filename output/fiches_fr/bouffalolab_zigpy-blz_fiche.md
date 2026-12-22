---
## bouffalolab/zigpy-blz
**Type :** Library
**Domaine :** IoT
**Score de pertinence :** 51/100
**Problème résolu :** Permettre aux modules radio Zigbee Bouffalo Lab (BLZ) de s'intégrer à zigpy, la pile Zigbee Python open-source, permettant à Home Assistant ZHA et aux autres plateformes compatibles zigpy de contrôler les appareils Zigbee via le matériel BLZ.
**Comment ça marche :** zigpy-blz est une bibliothèque Python qui agit comme adaptateur de pilote radio, traduisant entre l'interface Zigbee générique de zigpy et le protocole série Zigbee Bouffalo propriétaire de Bouffalo Lab (BZSP). Elle dépend de la bibliothèque zigpy centrale, communique avec les radios BLZ via UART/série, et peut être installée via PyPI ou directement à partir de la source. La bibliothèque s'intègre à Home Assistant via ZHA (Zigbee Home Automation) ou via le composant ZHA personnalisé BLZ, qui regroupe automatiquement zigpy-blz.
**Spécificité chinoise :** Bouffalo Lab est un fournisseur de semi-conducteurs chinois spécialisé dans les SoC IoT sans fil (série BL602, BL808). zigpy-blz est leur pilote d'intégration officiel pour la ligne de radios Zigbee BLZ, reliant Home Assistant à la pile de protocoles BZSP propriétaire de Bouffalo.
**Équivalent occidental :** zigpy-xbee (adaptateurs Digi XBee), zigpy-deconz (Dresden Elektronik ConBee II), zigpy-znp (Texas Instruments Z-Stack)
**Maturité :** Actif (★ 8, 5 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/zigpy-blz
---
