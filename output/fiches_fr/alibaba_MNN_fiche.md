---
## alibaba/MNN
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Déployer des modèles d'apprentissage profond pour l'inférence sur appareils mobiles et matériel périphérique avec haut débit et faible empreinte mémoire. Fournir un runtime unifié qui compile les modèles provenant de multiples frameworks (ONNX, TensorFlow, PyTorch) et les exécute sur appareil avec accélérateurs matériels.
**Comment ça marche :** MNN est un moteur d'inférence basé sur C++ qui accepte des définitions de modèles au format ONNX, TensorFlow et PyTorch, les compile en une représentation intermédiaire optimisée, et exécute l'inférence via des backends enfichables. Les backends incluent CPU (ARM NEON, x86 SSE, Xtensa, RISC-V), GPU (Metal, OpenGL, OpenCL, Vulkan), accélérateurs NPU/DSP (Qualcomm Hexagon, Apple Neural Engine) et support de quantification (INT8, INT4 QAT). Le framework inclut MNN-LLM pour l'inférence de grands modèles de langage sur mobile et MNN-Diffusion pour le déploiement de stable diffusion. Le système de compilation est CMake ; liaisons fournies pour Android/iOS/Python.
**Spécificité chinoise :** Développé par l'équipe technologique Taobao d'Alibaba et déployé dans plus de 30 applications mobiles Alibaba (Taobao, Tmall, Youku, DingTalk). MNN-Pocket-0.3B est un modèle de langage co-conçu à 300 millions de paramètres pour le suivi d'instructions en chinois/anglais, optimisé pour l'inférence sur smartphone avec une empreinte INT4 de 173 MB.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML (Apple), MediaPipe (Google)
**Maturité :** Actif (★ 11 sur Gitee, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNN
---
