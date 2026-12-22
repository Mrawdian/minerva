---
## paddlepaddle/paddle-lite
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 88/100
**Problème résolu :** Déployer des modèles d'inférence d'apprentissage profond du framework PaddlePaddle sur des appareils mobiles, embarqués et edge avec des performances optimisées. Fournit la quantification de modèles, la fusion de noyaux et l'exécution multiplateforme ciblant les téléphones (Android/iOS), les serveurs (x86/Linux) et les NPUs (Huawei Kirin/Ascend, Qualcomm QNN, Kunlun XPU).
**Comment ça marche :** Paddle Lite est un moteur d'inférence C++/Java/Python qui accepte des modèles au format PaddlePaddle (ou convertit depuis Caffe/TensorFlow/PyTorch via l'outil X2Paddle). L'outil opt effectue l'optimisation statique du modèle : quantification, fusion au niveau des opérateurs et sélection du backend. Les cibles de déploiement couvrent CPU ARM (Cortex-A/M), x86-64, Android/iOS et les pilotes NPU spécifiques aux fournisseurs (Huawei, Qualcomm, Kunlun). Des binaires précompilés et une compilation source basée sur Docker sont fournis.
**Spécificité chinoise :** Paddle Lite est le moteur d'inférence de Baidu pour PaddlePaddle (飞桨), le framework d'apprentissage profond open-source de Baidu. Il intègre explicitement les NPUs Huawei Kirin et Ascend, Qualcomm QNN et Kunlun XPU (昆仑芯), ciblant les écosystèmes matériels d'informatique edge chinois.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), PyTorch Mobile (Meta)
**Maturité :** Actif (★ 171 sur Gitee, 54 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/paddlepaddle/paddle-lite
---
