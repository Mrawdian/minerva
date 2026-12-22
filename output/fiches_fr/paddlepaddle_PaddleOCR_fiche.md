---
## paddlepaddle/PaddleOCR
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 72/100
**Problème résolu :** Convertir les documents PDF et les images en données structurées prêtes pour les LLM (JSON/Markdown) pour les applications RAG et agents. Fournir une reconnaissance optique de caractères multilingue (100+ langues) et une analyse de mise en page de documents avec une haute précision et une empreinte de calcul réduite pour le déploiement en périphérie.
**Comment ça marche :** PaddleOCR comprend PP-OCRv6 (détection et reconnaissance de texte dans 50 langues dans un seul modèle), PaddleOCR-VL-1.8 (VLM de documents 0.9B combinant l'analyse de mise en page PP-DocLayoutV4 avec la reconnaissance au niveau des régions et le post-traitement multipages), et PP-StructureV3 (extraction de coordonnées à grain fin incluant les cellules de tableau). Construit sur PaddlePaddle (un framework d'apprentissage profond de Baidu similaire à PyTorch), il prend en charge l'inférence sur GPU NVIDIA, CPU Intel, XPU Kunlunxin et autres accélérateurs IA ; génère Markdown ou JSON. Les dépendances principales sont les modèles de réseau de neurones et les analyseurs de structure de document.
**Spécificité chinoise :** Développé par Baidu dans le cadre de son écosystème PaddlePaddle ; le support natif de huit scripts de minorités ethniques (tibétain, ouïghour, kazakh, mongol, zhuang, bai, yi, coréen) reflète la priorité accordée à la diversité linguistique chinoise. Les intégrations avec Dify (plateforme d'application LLM open-source chinoise) et RAGFlow (affiliée à Baidu) indiquent l'intégration dans l'écosystème des agents IA chinois.
**Équivalent occidental :** Tesseract OCR (reconnaissance de texte open-source), LayoutLM/DocLayNet (compréhension de la structure de document), EasyOCR (moteur de reconnaissance multilingue)
**Maturité :** Stable (★ 4374, 1120 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/paddlepaddle/PaddleOCR
---
