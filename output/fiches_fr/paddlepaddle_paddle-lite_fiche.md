---
## paddlepaddle/paddle-lite
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 88/100
**Problème résolu :** Déployer des modèles d'inférence d'apprentissage profond entraînés dans PaddlePaddle sur des appareils mobiles, embarqués et périphériques avec des performances optimisées. Fournit la quantification de modèles, la fusion de noyaux et un runtime multiplateforme ciblant les téléphones, les accélérateurs de périphérie (Huawei Kirin/Ascend NPU, Qualcomm QNN) et les backends CPU.
**Comment ça marche :** Paddle Lite est un moteur d'inférence C++/Java/Python. Le pipeline : convertir les modèles PaddlePaddle (ou utiliser X2Paddle pour importer depuis Caffe/TensorFlow/PyTorch), optimiser via l'outil `opt` (quantification, fusion de sous-graphe, sélection de noyau), puis déployer en utilisant des bibliothèques précompilées ou une construction source (basée sur Docker pour la reproductibilité). Supporte ARM (Cortex-A/M), x86 et accélérateurs spécialisés (Huawei Kirin/Ascend, Qualcomm QNN, Kunlun XPU, Cambricon). Les backends incluent CPU, OpenCL, Metal et les runtimes spécifiques aux NPU.
**Spécificité chinoise :** Développé par Baidu comme successeur de Paddle-Mobile. Cible explicitement les écosystèmes de puces chinoises : Huawei Kirin et Ascend NPU, Kunlun XPU (puce Kunlun) et accélérateurs Cambricon (寒武纪).
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML (Apple)
**Maturité :** Actif (★ 171 sur Gitee, 54 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/paddlepaddle/paddle-lite
---
