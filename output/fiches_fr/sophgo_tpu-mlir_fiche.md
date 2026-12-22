---
## sophgo/tpu-mlir
**Type :** Tool
**Domaine :** Edge AI
**Score de pertinence :** 70/100
**Problème résolu :** Convertir les réseaux de neurones entraînés (PyTorch, ONNX, TFLite, Caffe) en binaires bmodel optimisés pour l'inférence sur les SoC TPU Sophgo, avec quantification intégrée (INT8, BF16, F16), calibrage et outils spécifiques aux LLM.
**Comment ça marche :** TPU-MLIR est une infrastructure compilateur basée sur MLIR qui accepte des modèles provenant de plusieurs frontends, les réduit à travers des couches de dialectes épurées (Top, Tpu), applique des passes de quantification (supportant INT8 symétrique/asymétrique, AWQ, GPTQ, AutoRound), effectue la planification mémoire via ordonnancement par groupe de couches et émet des exécutables bmodel. Écrit en C++ (noyau compilateur) avec liaisons Python pour la transformation de modèles et la conversion LLM. Cible les SoC TPU d'inférence ARM Sophgo BM1684, BM1684X, BM1688, plus les SoC vision RISC-V SG200x. Fourni sous forme de conteneur Docker avec wheels précompilées et compilation optionnelle depuis la source ; inclut model_runner, model_tool, validateurs de précision et un simulateur.
**Spécificité chinoise :** Sophgo (算能科技), société de conception sans usine basée à Beijing, conçoit les SoC TPU d'inférence série BM et les processeurs vision SG200x/SG2000/SG2002 autour desquels ce compilateur est construit à dessein. La chaîne d'outils permet l'inférence efficace de LLM Hugging Face (Qwen, MiniCPM-V, etc.) et de modèles vision (YOLOv5) sur matériel Sophgo.
**Équivalent occidental :** TensorFlow Lite Converter (Google), PyTorch Mobile (Meta), ONNX Runtime (Microsoft)
**Maturité :** Stable (★ 1037, 234 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/tpu-mlir
---
