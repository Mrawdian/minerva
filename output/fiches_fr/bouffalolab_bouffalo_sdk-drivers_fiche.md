---
## bouffalolab/bouffalo_sdk-drivers [MODIFIÉ]
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 64/100
**Problème résolu :** Fournit une couche d'abstraction matérielle (HAL), des paramètres RF et des pilotes au niveau du SoC pour le portefeuille de microcontrôleurs sans fil RISC-V de Bouffalo Lab (BL602/BL604, BL702/BL704/BL706, BL616/BL618, BL808), permettant le développement de firmware sans manipulation directe des registres.
**Comment ça marche :** Le dépôt contient des abstractions HAL, des paramètres d'étalonnage RF et des pilotes SoC écrits en C pour les microcontrôleurs RISC-V multicœurs de Bouffalo (qui utilisent des cœurs CPU T-Head dans certaines variantes). Il sert de fondation bas niveau pour le SDK Bouffalo plus large, gérant la gestion de l'horloge, le contrôle des périphériques et la configuration du sous-système sans fil. La base de code est organisée par famille de puces et n'accepte pas de demandes d'extraction (maintenue uniquement par Bouffalo Lab).
**Spécificité chinoise :** Bouffalo Lab (博流智能), une entreprise fabless indépendante basée à Nankin, conçoit ce SDK pour cibler ses propres microcontrôleurs sans fil RISC-V : BL602/BL604 (Wi-Fi + BLE), BL702/BL704/BL706 (BLE + Zigbee), BL616/BL618 (Wi-Fi 6 + BLE + Zigbee) et BL808 (multicœur).
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), couche Zephyr Board Support Package (Linux Foundation)
**Maturité :** Actif (★ 6, 2 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/bouffalo_sdk-drivers
---
