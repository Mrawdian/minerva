---
## bouffalolab/zigpy-blz
**Type :** Library
**Domaine :** IoT
**Score de pertinence :** 51/100
**Problème résolu :** Intégrer les radios Zigbee de Bouffalo Lab (BLZ) avec zigpy, permettant à ces radios de fonctionner avec l'intégration ZHA (Zigbee Home Automation) de Home Assistant et d'autres plates-formes compatibles avec zigpy.
**Comment ça marche :** zigpy-blz est une bibliothèque Python qui agit comme un pilote de périphérique pour la pile Zigbee zigpy, mettant en œuvre le support des radios Zigbee de Bouffalo Lab via le protocole série Zigbee de Bouffalo (BZSP). La bibliothèque établit une interface entre zigpy (la pile Zigbee Python open-source principale) et le matériel BLZ, permettant à Home Assistant ZHA et aux autres consommateurs zigpy de communiquer avec les périphériques Zigbee. L'installation se fait via pip ou PyPI; la bibliothèque s'intègre avec Home Assistant directement ou via le composant ZHA personnalisé BLZ.
**Spécificité chinoise :** Bouffalo Lab (博流智能), une entreprise fabless indépendante basée à Nankin, fabrique des MCU sans fil RISC-V, notamment les familles BL702/BL704/BL706 (BLE + Zigbee) et BL616/BL618 (Wi-Fi 6 + BLE + Zigbee) que cette bibliothèque cible.
**Équivalent occidental :** zigpy (organisation Zigpy), pilote ConBee II/RaspBee II (Phoscon), pilote ZigBee de Dresden Elektronik (communauté open-source)
**Maturité :** Actif (★ 8, 5 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/zigpy-blz
---
