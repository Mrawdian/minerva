---
## sophgo/sophon-sail
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Fournit une couche API unifiée C++ et Python pour le déploiement de l'inférence deep-learning sur les TPU SOPHON, abstrayant l'accélération matérielle pour le décodage vidéo, le prétraitement d'images et l'inférence de modèle.
**Comment ça marche :** SAIL (SOPHON Artificial Intelligent Library) encapsule libsophon, sophon-ffmpeg et sophon-opencv, exposant le décodage vidéo accéléré par matériel, les opérations BMCV (bitmap compute) et l'inférence TPU via une abstraction de gestion mémoire basée sur Tensor. Supporte trois modes de compilation : PCIE (carte d'inférence dans hôte x86), SOC (compilation croisée pour cible ARM embarquée) et ARM_PCIE (compilation croisée pour hôte ARM avec carte SOPHON). Fournit des liaisons C++ via pybind11 et interface Python optionnelle ; compile en bibliothèques dynamiques et en-têtes. Les dépendances incluent CMake, pybind11, spdlog et des précompilés tiers.
**Spécificité chinoise :** SAIL cible les TPU d'inférence SoC Sophgo BM1684/BM1684X/BM1688 (ARM Cortex-A) et les SoC de vision CV180x/CV181x/SG200x (cœurs RISC-V T-Head C906), permettant le déploiement de modèles deep-learning sur les accélérateurs propriétaires Sophgo pour l'inférence edge dans les applications embarquées et industrielles chinoises.
**Équivalent occidental :** NVIDIA TensorRT, Qualcomm Snapdragon Neural Processing Engine SDK
**Maturité :** Actif (★ 20, 3 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/sophon-sail
---
