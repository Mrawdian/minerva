---
## sophgo/cviruntime
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 56/100
**Problème résolu :** Fournit une bibliothèque runtime C/C++ et des outils de test pour déployer des modèles de réseaux de neurones sur les SoCs d'inférence TPU de Sophgo (BM1684/BM1684X/BM1688 et CV180x/CV181x). Abstrait la complexité matérielle pour que les développeurs puissent charger et exécuter des graphes d'inférence compilés .bmodel sans programmation TPU directe.
**Comment ça marche :** cviruntime est un SDK runtime écrit en C/C++ qui s'interface avec les fichiers .bmodel générés par le compilateur de Sophgo et les bibliothèques de noyaux TPU (bmkernel). Il comprend des utilitaires de test (test_cvimodel, test_bmnet_bmodel) pour la validation et l'évaluation des modèles sur des SoCs spécifiques (par ex. BM1880v2). La compilation supporte plusieurs modes d'exécution : exécution TPU native via bmkernel, ou simulation de jeu d'instructions via cmodel. Les dépendances incluent cvibuilder (génération d'en-tête de modèle) et soit bmkernel soit cmodel pour l'exécution.
**Spécificité chinoise :** Sophgo (算能科技) est une fabless company basée à Shanghai qui fabrique des SoCs d'inférence TPU BM1684/BM1684X/BM1688 (cœurs ARM Cortex-A) et des SoCs de vision CV180x/CV181x (cœurs RISC-V T-Head C906). Ce runtime est le SDK officiel pour déployer des modèles sur le matériel d'inférence accéléré par TPU de Sophgo.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), Apache TVM (open-source)
**Maturité :** Actif (★ 5, 12 forks, mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/cviruntime
---
