---
## alibaba/MNN
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Fournir un moteur d'inférence embarqué pour modèles d'apprentissage profond sur systèmes mobiles et embarqués, avec support du déploiement de LLM et modèles de diffusion sans dépendance cloud. MNN optimise l'empreinte mémoire et la latence pour les appareils à ressources limitées (smartphones, matériel IoT).
**Comment ça marche :** MNN est un framework d'inférence C++ avec support multi-backend (CPU, GPU, Qualcomm Hexagon DSP). Le moteur central inclut la quantification de modèles (INT4/W4A16 QAT), la fusion d'opérateurs et l'optimisation mémoire. MNN-LLM encapsule les LLM populaires (Qwen, Baichuan, Zhipu, LLAMA) pour l'exécution embarquée. MNN-Diffusion fournit l'inférence Stable Diffusion. Le framework expose les APIs C++ et Python. MNN-Pocket-0.3B est un modèle de langage d'instructions de 300M paramètres optimisé pour le déploiement mobile, atteignant 350 tok/s sur iPhone.
**Spécificité chinoise :** Alibaba (Hangzhou) développe MNN pour un usage interne sur 30+ applications (Taobao, Tmall, Youku, DingTalk, Xianyu) couvrant 70+ scénarios. Le framework cible à la fois les Android/iOS courants et les LLM chinois (série Qwen, Baichuan).
**Équivalent occidental :** ONNX Runtime (Microsoft), MediaPipe
**Maturité :** Actif (★ 11 sur Gitee, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNN
---
