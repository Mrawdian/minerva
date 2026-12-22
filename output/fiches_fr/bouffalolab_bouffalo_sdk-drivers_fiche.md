---
## bouffalolab/bouffalo_sdk-drivers [MODIFIÉ]
**Type :** Driver
**Domaine :** Embarqué
**Score de pertinence :** 64/100
**Problème résolu :** Fournir une couche d'abstraction matérielle (HAL) open-source, une gestion des paramètres RF et des pilotes système sur puce pour les plateformes de microcontrôleurs Bouffalo Lab, éliminant l'enfermement propriétaire aux distributions de pilotes.
**Comment ça marche :** Le SDK contient des abstractions HAL (lhal), des tables de paramètres RF (rfparam) et des pilotes spécifiques au SoC écrits en C. Il agit comme un pont bas niveau entre les chargeurs d'amorçage/RTOS et les circuits intégrés Bouffalo Lab. Aucune dépendance externe n'est répertoriée dans les métadonnées accessibles ; l'intégration s'effectue généralement au sein des systèmes de compilation embarqués ciblant les SoC Bouffalo Lab. Le projet déclare explicitement « aucune prise en charge des PR », indiquant qu'il s'agit d'une distribution snapshot plutôt qu'un projet à contributions ouvertes.
**Spécificité chinoise :** Bouffalo Lab est une entreprise de semi-conducteurs fabless basée à Shanghai spécialisée dans les SoC sans fil et IoT (BL602, BL616, BL618, etc.). Ce projet est la distribution officielle de pilotes pour leur gamme de circuits intégrés, ancrant le développement de l'écosystème dans le secteur des microcontrôleurs et appareils IoT chinois.
**Équivalent occidental :** ST Microelectronics STM32Cube HAL, NXP MCUXpresso SDK, pilotes d'appareils Espressif ESP-IDF
**Maturité :** Actif (★ 6, 2 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/bouffalolab/bouffalo_sdk-drivers
---
