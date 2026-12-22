---
## paddlepaddle/PaddleOCR
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 72/100
**Problème résolu :** Extraire du texte et des données structurées de fichiers PDF et images avec OCR multilingue et analyse de mise en page de documents, convertissant les documents visuels en sortie JSON/Markdown prête pour LLM au moment de l'inférence sur du matériel edge/cloud.
**Comment ça marche :** PaddleOCR comprend PP-OCRv6 (détection et reconnaissance de texte de scène, 50 langues dans un modèle unifié), PP-StructureV3 (analyse de tableau/mise en page avec coordonnées de cellules), et PaddleOCR-VL-1.8 (VLM de documents 0.9B combinant l'analyse de mise en page PP-DocLayoutV4 avec reconnaissance au niveau des régions). Construit sur le framework d'apprentissage profond PaddlePaddle de Baidu; les backends d'inférence ciblent GPU NVIDIA, CPU Intel, XPU Kunlunxin, et accélérateurs IA non spécifiés; le langage d'implémentation principal est Python avec noyaux d'inférence C++.
**Spécificité chinoise :** PaddleOCR fait partie de l'écosystème PaddlePaddle de Baidu. VL-1.8 ajoute un support natif pour huit écritures de minorités ethniques (tibétain, ouïghour, kazakh, mongol, zhuang, bai, yi et coréen), ciblant les benchmarks d'analyse de documents et les cas d'usage courants en Chine et régions voisines.
**Équivalent occidental :** EasyOCR (Jaided AI), Tesseract OCR (Google), Surya (AI2)
**Maturité :** Stable (★ 4374 sur Gitee, 1120 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/paddlepaddle/PaddleOCR
---
