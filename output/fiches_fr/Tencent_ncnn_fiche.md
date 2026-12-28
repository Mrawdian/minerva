---
## Tencent/ncnn [MODIFIÉ]
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 82/100
**Problème résolu :** Déployer efficacement des modèles d'apprentissage profond sur des appareils mobiles, embarqués et de bureau sans dépendances de runtime tierces. Fournit une inférence CPU rapide et GPU Vulkan avec conversion de modèles à partir de formats PyTorch, ONNX et Caffe.
**Comment ça marche :** ncnn est un moteur d'inférence C++ avec des API C et Python, optimisé pour l'inférence CPU ARM NEON et l'accélération GPU Vulkan. Il inclut pnnx, un convertisseur de modèles qui accepte les formats PyTorch, ONNX et Caffe et génère les fichiers param/bin de ncnn. Le framework supporte la quantification fp16 et int8, les graphes multi-entrée/multi-sortie et le chargement de modèles en mémoire mappée directe. Se compile sur Linux, Windows, macOS, Android, iOS, WebAssembly, HarmonyOS, Raspberry Pi, Jetson et autres cibles embarquées.
**Spécificité chinoise :** ncnn est maintenu par Tencent Youtu Lab (腾讯优图实验室), le groupe de recherche en vision par ordinateur de Tencent basé à Shenzhen. Le framework est déployé dans plusieurs grandes applications grand public de Tencent : QQ, WeChat, Qzone et Pitu (天天P图).
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML
**Maturité :** Actif (★ 308 sur Gitee, 3 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Tencent/ncnn
---
