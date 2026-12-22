---
## alibaba/MNN [MODIFIÉ]
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Déployer des modèles d'apprentissage profond pour l'inférence et l'entraînement sur des appareils mobiles, des systèmes embarqués et du matériel IoT avec une consommation minimale de mémoire et d'énergie. MNN fournit un moteur d'inférence embarqué qui évite les allers-retours vers le cloud pour les tâches sensibles à la latence comme le traitement vidéo en temps réel, la recherche d'images et les systèmes de recommandation.
**Comment ça marche :** MNN est un framework d'inférence C++ avec support multi-backend (CPU, GPU, NPU, Hexagon DSP). Il inclut MNN-LLM pour le déploiement de modèles de langage (supporte Qwen, Baichuan, Zhipu, Llama), MNN-Diffusion pour l'inférence stable diffusion, et des outils de quantification de modèles (INT4 QAT mentionné pour des modèles de 300M paramètres atteignant 350 tok/s sur appareils ARM). La base de code supporte les cibles Android, iOS et Linux embarqué. MNN-Pocket-0.3B est un modèle de suivi d'instructions de 300M paramètres optimisé pour mobile : le binaire quantisé INT4 occupe 173 MB et s'exécute sur iPhone.
**Spécificité chinoise :** MNN est le moteur d'inférence propriétaire d'Alibaba, déployé dans 30+ applications Alibaba (Taobao, Tmall, Youku, DingTalk, Xianyu) couvrant 70+ scénarios incluant le streaming en direct, les courtes vidéos et les systèmes de recommandation. Le framework s'intègre avec les modèles LLM chinois (Qwen, Baichuan, Zhipu) et inclut des applications comme MNN TaoAvatar pour l'IA multimodale hors ligne avec ASR/TTS chinois.
**Équivalent occidental :** ONNX Runtime (Microsoft), MediaPipe
**Maturité :** Actif (★ 11 sur Gitee, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNN
---
