---
## Tencent/ncnn [MODIFIÉ]
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 82/100
**Problème résolu :** Déployer efficacement des modèles d'apprentissage profond sur des appareils mobiles, embarqués et de bureau sans dépendances de runtime tierces. Fournit l'inférence CPU et GPU Vulkan avec une empreinte mémoire minimale et des outils pour convertir les modèles PyTorch, ONNX et Caffe au format ncnn optimisé.
**Comment ça marche :** ncnn est un moteur d'inférence C++ avec des liaisons C et Python. Il inclut pnnx, un convertisseur de modèles qui accepte les entrées PyTorch, ONNX et Caffe et produit le format de paramètres binaires/modèles de ncnn. Le runtime supporte les optimisations ARM NEON pour les processeurs mobiles, l'ordonnancement multi-cœurs CPU et l'accélération GPU Vulkan optionnelle. Il gère la quantification fp16 et int8, les couches personnalisées, avec chargement direct de modèles mappés en mémoire.
**Spécificité chinoise :** Développé par Tencent Youtu Lab (腾讯优图实验室), le groupe de recherche en vision par ordinateur de Tencent. ncnn est déployé dans les applications à grande échelle de Tencent, notamment WeChat, QQ, Qzone et Pitu (天天P图), indiquant une intégration dans l'écosystème social et de messagerie le plus grand de Chine.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML
**Maturité :** Actif (★ 308 sur Gitee, 3 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Tencent/ncnn
---
