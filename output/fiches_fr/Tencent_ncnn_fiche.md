---
## Tencent/ncnn [MODIFIÉ]
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 82/100
**Problème résolu :** Déployer des modèles d'apprentissage profond (PyTorch, ONNX, Caffe) sur des appareils mobiles, embarqués et edge avec une empreinte minimale et sans dépendances de runtime externes. Fournit une inférence CPU efficace sur processeurs ARM et accélération GPU via Vulkan.
**Comment ça marche :** Moteur d'inférence C++ pur avec API C et liaisons Python. Inclut le convertisseur pnnx pour l'importation de modèles PyTorch/ONNX et ncnnoptimize pour la quantification (int8, fp16) et l'optimisation du graphe. Backend CPU avec optimisations ARM NEON et planification multi-cœurs ; backend GPU Vulkan optionnel. Supporte le mappage direct en mémoire des fichiers de modèle .param et .bin. Cible Linux, Windows, macOS, Android, iOS, WebAssembly, HarmonyOS, Raspberry Pi, Jetson et autres plates-formes embarquées.
**Spécificité chinoise :** Développé par TuGraph Lab de Tencent ; déployé dans les applications Tencent en production (WeChat, QQ, QZone, Pitu). Aucune dépendance vis-à-vis de fournisseurs de chipsets chinois spécifiques ; cible le matériel ARM standard et compatible Vulkan.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft/Facebook), MobileNet/PyTorch Mobile (Facebook)
**Maturité :** Actif (★ 308, 3 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Tencent/ncnn
---
