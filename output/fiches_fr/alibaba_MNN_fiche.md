---
## alibaba/MNN [MODIFIÉ]
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Déployer des modèles d'apprentissage profond (LLM, modèles de diffusion, vision transformers) avec une faible latence et une empreinte mémoire réduite sur appareils mobiles, systèmes embarqués et matériel IoT ; activer l'inférence locale sans dépendance au cloud sur des architectures hétérogènes (SoC mobiles, DSP Qualcomm Hexagon, processeurs embarqués).
**Comment ça marche :** MNN est un moteur d'inférence C++/Python avec architecture modulaire de backend supportant plusieurs accélérateurs matériels : DSP Qualcomm Hexagon (via backend dédié), intégration GPU/NPU mobile et exécution CPU de secours. Les composants principaux incluent la quantification de modèles (INT4 W4A16 QAT), le runtime transformer (MNN-LLM pour Qwen/Baichuan/LLAMA), l'inférence de diffusion (MNN-Diffusion pour Stable Diffusion) et le support des modèles de vision. Les sorties de compilation sont compactes (173 Mo pour des modèles de 300M paramètres avec quantification INT4) avec des objectifs de débit mesurés (350 tokens/sec sur iPhone). Implémentation de référence : MNN-Pocket-0.3B (LLM de suivi d'instructions chinois/anglais).
**Spécificité chinoise :** Développé par Alibaba et éprouvé dans 30+ applications internes (Taobao, Tmall, Youku, DingTalk). Intégré à l'écosystème de modèles d'Alibaba (série LLM Qwen, modèles multimodaux Qwen-VL). Pas de liaison explicite avec un fournisseur de chipset ; cible les SoC mobiles usuels et les DSP Qualcomm Hexagon disponibles mondialement.
**Équivalent occidental :** TensorFlow Lite (Google), MediaPipe (Google), CoreML (Apple), ONNX Runtime (Microsoft/consortium ouvert)
**Maturité :** Actif (★ 11, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNN
---
