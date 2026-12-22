---
## alibaba/MNN
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Déployer des modèles d'apprentissage profond pour l'inférence et l'entraînement sur des appareils mobiles, des systèmes embarqués et des plateformes IoT avec une empreinte mémoire minimale et une latence faible. MNN-LLM étend cela pour exécuter de grands modèles de langage localement sur les téléphones et les appareils de périphérie sans connectivité cloud.
**Comment ça marche :** MNN est un framework d'inférence et d'entraînement C++ avec support multi-backend (CPU, GPU, NPU, Hexagon DSP). Il inclut MNN-LLM pour le déploiement de LLM (supportant Qwen, Baichuan, Zhipu, LLAMA), MNN-Diffusion pour l'inférence de stable diffusion, et MNN-Pocket-0.3B, un modèle de langage avec 300M paramètres et quantification INT4 (173 MB taille on-device, 350 tok/s sur iPhone). L'abstraction backend inclut l'accélération Qualcomm Hexagon DSP. MNN-LLM supporte la quantification KV-cache, le batching continu et le décodage spéculatif. Aucune cible matérielle spécifique (architecture CPU) n'est nommée dans le README au-delà de « mobile » et « IoT ».
**Spécificité chinoise :** MNN est le moteur d'inférence propriétaire d'Alibaba, développé par son équipe technologique Taobao et déployé dans plus de 30 applications Alibaba (Taobao, Tmall, Youku, DingTalk). MNN-Pocket-0.3B a été co-conçu par Alibaba pour le suivi d'instructions chinois/anglais et publié sous Apache 2.0.
**Équivalent occidental :** TensorFlow Lite/LiteRT (Google), ONNX Runtime (Microsoft), CoreML (Apple), MediaPipe (Google)
**Maturité :** Actif (★ 11 sur Gitee, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNN
---
