---
## paddlepaddle/paddle-lite
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 88/100
**Problème résolu :** Déployer des modèles d'apprentissage profond entraînés dans PaddlePaddle sur des appareils mobiles, embarqués et périphériques avec des performances d'inférence optimisées. Fournit la conversion du format de modèle à partir de frameworks comme Caffe, TensorFlow, PyTorch via X2Paddle, et applique la quantification, la fusion de noyaux et l'optimisation des opérateurs pour réduire la taille du modèle et la latence.
**Comment ça marche :** Paddle Lite est un moteur d'inférence écrit en C++ avec une architecture modulaire supportant plusieurs backends : backends ARM CPU, x86, OpenCL, Metal et NPU (Huawei Kirin/Ascend, Qualcomm QNN, Kunlun XPU, Cambricon). L'outil opt effectue l'optimisation du modèle et l'analyse de la couverture des opérateurs. Il expose les API C++, Java et Python. Les modèles sont préparés via l'API save_inference_model de PaddlePaddle, convertis via X2Paddle si nécessaire, puis optimisés via opt avant le déploiement à l'exécution via des bibliothèques précompilées ou une compilation source basée sur Docker.
**Spécificité chinoise :** Développé par Baidu en tant que successeur de Paddle-Mobile dans l'écosystème PaddlePaddle. L'intégration avec les NPU Huawei Kirin/Ascend et Kunlun XPU (accélérateurs de puces chinoises) reflète l'accent mis sur les plateformes matérielles chinoises ; largement déployé dans les services internes de Baidu et par les entreprises chinoises.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Linux Foundation/Meta), MediaPipe (Google), CoreML (Apple)
**Maturité :** Actif (★ 171, 54 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/paddlepaddle/paddle-lite
---
