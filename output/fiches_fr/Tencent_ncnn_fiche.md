---
## Tencent/ncnn
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 82/100
**Problème résolu :** Déployer efficacement des modèles de deep learning sur des appareils à ressources limitées (téléphones mobiles, systèmes embarqués, appareils edge) sans dépendances runtime tierces. ncnn fournit un moteur d'inférence léger optimisé pour l'exécution CPU et GPU Vulkan avec outils de conversion de modèles depuis PyTorch, ONNX et Caffe.
**Comment ça marche :** ncnn est un framework d'inférence C++ avec API C et bindings Python. Le noyau supporte l'optimisation CPU ARM NEON, l'ordonnancement multi-cœur, l'accélération GPU Vulkan, la quantification int8/fp16 et l'allocation mémoire explicite. Le pipeline de conversion de modèles utilise pnnx (PyTorch vers ncnn), onnx2ncnn et caffe2ncnn. Les plates-formes supportées incluent Linux, Windows, macOS, Android, iOS, WebAssembly, HarmonyOS, Raspberry Pi et Jetson (cibles ARM et x86). Aucune dépendance BLAS ou NNPACK requise.
**Spécificité chinoise :** ncnn est maintenu par le Tencent Youtu Lab (腾讯优图实验室), le groupe de recherche en vision par ordinateur de Tencent. Le framework est déployé en production dans plusieurs applications Tencent incluant WeChat (微信), QQ et Pitu (天天P图), et cible les appareils mobiles Android et iOS courants basés sur ARM largement utilisés en Chine.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), PyTorch Mobile (Meta)
**Maturité :** Actif (★ 308 sur Gitee, 3 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Tencent/ncnn
---
