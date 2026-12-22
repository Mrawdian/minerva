---
## sophgo/tpu-mlir
**Type :** Tool
**Domaine :** Edge AI
**Score de pertinence :** 70/100
**Problème résolu :** Convertir des réseaux de neurones pré-entraînés de PyTorch, ONNX, TFLite et Caffe en binaires bmodel optimisés pour l'exécution sur les SoCs d'inférence Sophgo TPU (BM1684/BM1684X/BM1688), avec quantification intégrée (INT8, BF16, F16), calibrage et pipelines de compilation spécifiques aux LLM.
**Comment ça marche :** TPU-MLIR est un framework compilateur construit sur LLVM/MLIR qui abaisse les réseaux de neurones via deux dialectes personnalisés (Top et Tpu) et applique des optimisations basées sur des motifs, une planification mémoire par groupe de couches et des passes de quantification. Les front-ends analysent les modèles PyTorch, ONNX, TFLite et Caffe ; le pipeline IR inclut le support des schémas de quantification (INT8 symétrique/asymétrique, AWQ, GPTQ, AutoRound) et génère des fichiers bmodel. Il inclut des outils auxiliaires (model_runner, model_tool, simulator, visualizer) et est fourni sous forme d'image Docker et de wheel Python. Langage principal : C++ (internals du compilateur) avec Python (scripts et outils de conversion accessibles à l'utilisateur).
**Spécificité chinoise :** Sophgo (算能科技) est une entreprise de conception de semiconducteurs sans usine basée à Shanghai qui conçoit les SoCs d'inférence TPU BM1684/BM1684X/BM1688 (cœurs ARM Cortex-A) pour lesquels TPU-MLIR génère des binaires optimisés. Le toolkit inclut une conversion en une seule étape pour les LLM HuggingFace (Qwen, MiniCPM-V) ciblant ces accélérateurs Sophgo.
**Équivalent occidental :** TensorFlow Lite Converter (Google), ONNX Runtime (Microsoft), Apache TVM (open source), TensorRT (NVIDIA)
**Maturité :** Stable (★ 1037, 234 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/tpu-mlir
---
