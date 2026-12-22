---
## paddlepaddle/paddle-lite
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 88/100
**Problème résolu :** Déployer des modèles d'inférence d'apprentissage profond entraînés dans PaddlePaddle sur des appareils mobiles, embarqués et périphériques avec un encombrement et une latence minimaux. Prend en charge plusieurs accélérateurs matériels (CPU ARM, NPU, XPU, QNN) et plateformes mobiles (Android, iOS) via un seul moteur d'inférence.
**Comment ça marche :** Paddle Lite est un moteur d'inférence C++/Java/Python qui accepte le format de modèle PaddlePaddle (ou les modèles convertis de Caffe, TensorFlow, PyTorch via l'outil X2Paddle). L'outil en ligne de commande opt optimise les modèles via la quantification, la fusion d'opérateurs et la sélection de noyau par matériel cible. Le moteur d'exécution prend en charge CPU ARM (32/64 bits), x86, OpenCL, Metal et les backends NPU incluant Huawei Kirin/Ascend, Kunlun XPU et Qualcomm QNN. Les binaires officiels sont disponibles pour Android, iOS, x86 et macOS ; la compilation croisée basée sur Docker est prise en charge.
**Spécificité chinoise :** Développé par Baidu en tant que successeur de Paddle-Mobile. Cible explicitement le matériel NPU chinois incluant Huawei Kirin et Ascend, Kunlun XPU (de Kunlun) et les accélérateurs Cambricon ; s'intègre avec l'écosystème ML de production de Baidu et le zoo de modèles.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), Core ML Tools (Apple)
**Maturité :** Actif (★ 171 sur Gitee, 54 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/paddlepaddle/paddle-lite
---
