---
## bouffalolab/bouffalo_sdk-drivers
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 64/100
**Problème résolu :** Fournir une couche d'abstraction matérielle (HAL), des paramètres RF et des pilotes au niveau du SoC pour la famille de microcontrôleurs sans fil RISC-V de Bouffalo Lab (BL602/BL604, BL702/BL704/BL706, BL616/BL618, BL808), permettant le développement de microprogrammes sans accès direct aux registres.
**Comment ça marche :** Le référentiel contient du code de pilote bas niveau (lhal), des tableaux de paramètres d'accord RF (rfparam) et des pilotes spécifiques au SoC pour les microcontrôleurs RISC-V de Bouffalo Lab. Il est écrit en C et sert de couche d'abstraction matérielle pour le SDK Bouffalo. Les cibles prises en charge incluent BL602/BL604 (Wi-Fi + BLE), BL702/BL704/BL706 (BLE + Zigbee), BL616/BL618 (Wi-Fi 6 + BLE + Zigbee) et BL808 (multicœur avec cœurs RISC-V T-Head). L'absence de support PR indique qu'il s'agit d'un miroir en lecture seule ou d'une distribution du fournisseur.
**Spécificité chinoise :** Bouffalo Lab (博流智能) est une entreprise fabless indépendante basée à Nankin conçevant des microcontrôleurs sans fil RISC-V avec Wi-Fi, BLE et Zigbee intégrés ; ce référentiel fournit la pile de pilotes pour tout le portefeuille de puces.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturité :** Actif (★ 6, 2 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/bouffalo_sdk-drivers
---
