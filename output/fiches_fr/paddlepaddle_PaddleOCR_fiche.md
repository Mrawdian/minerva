---
## paddlepaddle/PaddleOCR
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 72/100
**Problème résolu :** Extraire le texte et la structure des documents à partir de fichiers PDF et d'images dans des formats structurés (JSON, Markdown) adaptés aux pipelines LLM et aux systèmes RAG, supportant plus de 100 langues et scripts rares avec une empreinte modèle minimale.
**Comment ça marche :** PaddleOCR comprend PP-OCRv6 (détection et reconnaissance de texte en scène, 50 langues dans un seul modèle), PP-StructureV3 (analyse de mise en page PDF/image avec coordonnées de cellules), PaddleOCR-VL-1.8 (un modèle VLM de document de 0,9B combinant l'analyse de mise en page PP-DocLayoutV4 avec reconnaissance au niveau régional), et PP-ChatOCR (extraction d'informations clés). Construit sur PaddlePaddle (framework de deep-learning Python de Baidu), écrit principalement en Python, avec support d'inférence sur les GPU NVIDIA, les CPU Intel, Kunlunxin XPU et autres accélérateurs.
**Spécificité chinoise :** PaddleOCR est la suite OCR et d'analyse de documents de qualité production de Baidu, faisant partie de l'écosystème PaddlePaddle. Elle vise le déploiement sur Kunlunxin (un accélérateur domestique chinois) aux côtés du matériel cloud et edge standard.
**Équivalent occidental :** Tesseract (open source), EasyOCR (académique), Surya OCR (Datalab)
**Maturité :** Stable (★ 4374 sur Gitee, 1120 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/paddlepaddle/PaddleOCR
---
