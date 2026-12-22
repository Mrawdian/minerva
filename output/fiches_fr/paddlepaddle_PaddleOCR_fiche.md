---
## paddlepaddle/PaddleOCR
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 72/100
**Problème résolu :** Extraire le texte et la structure des documents à partir de fichiers PDF et d'images dans des formats lisibles par machine (JSON/Markdown) adaptés aux pipelines LLM et aux flux de travail d'analyse de documents. Fournit une OCR multilingue et une analyse de mise en page comme bibliothèque unifiée, éliminant la nécessité de chaîner des outils propriétaires fermés ou monolingues distincts.
**Comment ça marche :** PaddleOCR est une bibliothèque d'inférence Python/C++ construite sur PaddlePaddle (framework d'apprentissage profond de Baidu). Modèles principaux : PP-OCRv6 (détection et reconnaissance de texte, plus de 100 langues via modèle unifié), PaddleOCR-VL-1.8 (VLM multimodal 0.9B pour l'analyse de documents avec analyse de mise en page via PP-DocLayoutV4), et PP-StructureV3 (conversion PDF/image-vers-JSON consciente de la structure). Supporte l'inférence CPU sur x86/ARM et accélérateurs (GPU NVIDIA, Intel XPU, Kunlunxin XPU). Les modèles sont quantifiés et optimisés pour le déploiement edge/cloud.
**Spécificité chinoise :** PaddleOCR fait partie de l'écosystème PaddlePaddle (飞桨), le framework d'apprentissage profond open-source de Baidu. Le projet s'intègre aux services cloud chinois et est largement adopté dans les écosystèmes LLM et RAG chinois (Dify, RAGFlow, Cherry Studio) ; il ajoute également un support natif pour les scripts des minorités chinoises (tibétain, ouïghour, mongol, zhuang, bai, yi) et est optimisé pour Kunlunxin XPU (un accélérateur IA chinois).
**Équivalent occidental :** Tesseract (open source), EasyOCR (open source), homologues d'analyse de documents de PaddleOCR dans la technologie documentaire IA : Transformers Hugging Face avec Vision Transformers, Azure Document Intelligence / Google Document AI
**Maturité :** Stable (★ 4374 sur Gitee, 1120 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/paddlepaddle/PaddleOCR
---
