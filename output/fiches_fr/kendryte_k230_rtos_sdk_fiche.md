---
## kendryte/k230_rtos_sdk
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 50/100
**Problème résolu :** Fournit un SDK complet et un environnement de compilation pour les SoCs RISC-V K230 exécutant l'RTOS RT-Smart, éliminant le besoin d'assembler les outils et la documentation séparément. Permet le prototypage rapide de MicroPython sur les cartes K230 via l'intégration CanMV_K230.
**Comment ça marche :** Le SDK est construit sur la puce K230 (cœurs duaux T-Head C908, RISC-V) et le système d'exploitation temps réel RT-Smart. Les artefacts de développement incluent les images firmware quotidiennes et stables pré-construites au format gzip, disponibles depuis le serveur de téléchargement de Canaan et le portail développeur. La compilation peut s'effectuer à l'intérieur d'un conteneur Docker (recommandé pour l'isolation) ou sur Ubuntu 20.04/22.04 LTS nu. Le flashage du firmware utilise `dd` sur Linux ou les outils Windows fournis par le fournisseur ; la documentation référence la compilation firmware personnalisée via un guide BUILD séparé.
**Spécificité chinoise :** Canaan Inc. (嘉楠科技) développe le SoC RISC-V K230 pour l'IA en périphérie avec accélérateur KPU pour l'inférence sur appareil ; ce SDK est le framework officiel Canaan pour cette famille de puces. L'application de référence CanMV_K230 démontre MicroPython sur K230, reliant la carte au compilateur de modèles de Canaan (nncase) pour l'inférence quantifiée sur le KPU.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturité :** Actif (★ 20, 20 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/kendryte/k230_rtos_sdk
---
