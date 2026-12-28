---
## alibaba/MNN [MODIFIÉ]
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 60/100
**Problème résolu :** Déployer des modèles d'apprentissage profond pour l'inférence sur appareils mobiles, IoT et systèmes embarqués avec une empreinte mémoire et une latence minimales. MNN fournit un moteur d'exécution qui optimise l'exécution des modèles sur du matériel divers avec support de la quantification, de la compilation de modèles et de l'accélération matérielle.
**Comment ça marche :** MNN est un moteur d'inférence basé sur C++ qui accepte les modèles entraînés (supportant ONNX, TensorFlow, PyTorch via conversion) et les compile en code binaire optimisé pour les appareils cibles. Il inclut des backends pour CPU (ARM NEON, x86), GPU (Vulkan, Metal) et accélérateurs spécialisés (Qualcomm Hexagon DSP). MNN-LLM étend le moteur principal pour servir de grands modèles de langage embarqués avec support de quantification (INT4 W4A16 QAT). MNN-Diffusion permet de même l'inférence stable diffusion sur mobile. Le framework est écrit en C++ avec des bindings pour Python et les plateformes mobiles (iOS/Android via JNI).
**Spécificité chinoise :** MNN est le moteur d'inférence propriétaire d'Alibaba, déployé dans 30+ applications Alibaba (Taobao, Tmall, Youku, DingTalk). Le modèle MNN-Pocket-0.3B est un LLM à 300M paramètres conçu pour le chinois/anglais et entraîné spécifiquement pour les contraintes de ressources mobiles, disponible sur ModelScope et Hugging Face.
**Équivalent occidental :** ONNX Runtime (Microsoft), MediaPipe
**Maturité :** Actif (★ 10 sur Gitee, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNN
---
