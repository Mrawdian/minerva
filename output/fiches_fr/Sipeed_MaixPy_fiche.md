---
## Sipeed/MaixPy
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 47/100
**Problème résolu :** Fournir un SDK basé sur Python pour déployer la vision par ordinateur et l'inférence IA sur des appareils périphériques basse consommation (cartes MaixCAM alimentées par Sophgo SG2002), fourni avec une infrastructure d'entraînement (MaixHub) et un IDE (MaixVision) pour réduire les obstacles au prototypage d'applications IA embarquées.
**Comment ça marche :** MaixPy est un framework Python avec des liaisons vers des bibliothèques C/C++ s'exécutant sur Sophgo SG2002 (doté de cœurs CPU RISC-V T-Head et d'une NPU). Il expose des API pour la capture de caméra, la sortie affichage, l'inférence de réseaux de neurones (via le moteur d'exécution de modèles intégré), les E/S série et le traitement audio. Le moteur principal est écrit en C/C++ ; les wrappers Python sont situés au-dessus. MaixHub est un service cloud compagnon pour l'entraînement et la compilation de modèles (format .mud). MaixVision est un IDE de bureau pour éditer, exécuter et déboguer les scripts MaixPy sur le matériel MaixCAM connecté.
**Spécificité chinoise :** Sipeed (矽速科技, Shenzhen) a conçu le matériel MaixCAM autour du processeur SG2002 de Sophgo, qui intègre des cœurs CPU RISC-V T-Head et une NPU. MaixHub est la plateforme d'entraînement en ligne propriétaire exploitée par Sipeed pour le développement et l'optimisation de modèles.
**Équivalent occidental :** TensorFlow Lite (Google), PyTorch Mobile (Meta), ONNX Runtime (Microsoft)
**Maturité :** Actif (★ 2 sur Gitee, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Sipeed/MaixPy
---
