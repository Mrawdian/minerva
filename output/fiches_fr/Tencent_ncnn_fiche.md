---
## Tencent/ncnn
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 82/100
**Problème résolu :** Déployer efficacement des modèles d'apprentissage profond sur des appareils mobiles, embarqués et de bureau sans dépendances d'exécution tierces. Fournit l'inférence CPU et GPU avec une empreinte mémoire minimale et des outils pour convertir les modèles PyTorch, ONNX et Caffe au format ncnn optimisé.
**Comment ça marche :** ncnn est un moteur d'inférence C++ avec des API C et Python, ciblant ARM NEON (mobile), les CPU multicœurs et les backends GPU Vulkan. Il inclut pnnx, un convertisseur de modèles qui accepte les entrées PyTorch, ONNX et Caffe et produit les formats binaires .param et .bin de ncnn. Le framework supporte le stockage fp16, la quantification int8, les graphes multi-entrée/sortie et le chargement direct de modèles mappés en mémoire. Des compilations sont fournies pour Linux, Windows, macOS, Android, iOS, WebAssembly, HarmonyOS, Raspberry Pi, Jetson et les cibles embarquées.
**Spécificité chinoise :** ncnn est le premier projet open source du Tencent Youtu Lab (优图实验室) et est déployé dans les applications grand public de Tencent incluant QQ, Qzone, WeChat et Pitu (天天 P 图). Il a été conçu spécifiquement pour l'inférence mobile sur les écosystèmes de smartphones chinois et est intégré à l'écosystème de Tencent.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML (Apple)
**Maturité :** Actif (★ 308 sur Gitee, 3 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Tencent/ncnn
---
