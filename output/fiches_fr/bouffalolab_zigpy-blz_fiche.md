---
## bouffalolab/zigpy-blz
**Type :** Library
**Domaine :** IoT
**Score de pertinence :** 51/100
**Problème résolu :** Intégrer les radios Zigbee Bouffalo Lab dans zigpy, une pile Zigbee Python open-source, permettant leur utilisation dans Home Assistant ZHA et autres systèmes domotiques basés sur Zigbee.
**Comment ça marche :** zigpy-blz est une bibliothèque adaptateur Python qui implémente le protocole série Zigbee Bouffalo (BZSP) pour communiquer avec les radios Zigbee BLZ de Bouffalo Lab. Elle se connecte à zigpy (la pile Zigbee en amont) en tant que pilote radio, traduisant les opérations Zigbee de haut niveau en commandes série envoyées au micrologiciel radio. La bibliothèque supporte l'installation via PyPI et s'intègre au composant ZHA (Zigbee Home Automation) de Home Assistant via un complément ZHA personnalisé. Les dépendances incluent zigpy et la couche de communication série.
**Spécificité chinoise :** Bouffalo Lab (博流智能), une fabless basée à Nankin, conçoit des MCU sans fil RISC-V incluant la série BL702/BL704/BL706 qui combinent BLE et Zigbee ; cette bibliothèque permet à ces SoC de fonctionner comme coordinateurs et routeurs Zigbee dans les déploiements domotiques.
**Équivalent occidental :** qui est la pile en amont elle-même ; pour les adaptateurs radio Zigbee : zigpy-xbee (Xbee, Digi), zigpy-deconz (ConBee, Phoscon), zigpy-znp (TI Z-Stack)
**Maturité :** Actif (★ 8, 5 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/zigpy-blz
---
