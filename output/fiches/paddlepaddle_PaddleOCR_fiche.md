---
## paddlepaddle/PaddleOCR
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 72/100
**Problem solved:** Extract text and document structure from PDF files and images into structured formats (JSON, Markdown) suitable for LLM pipelines and RAG systems, supporting 100+ languages and rare scripts with minimal model footprint.
**How it works:** PaddleOCR comprises PP-OCRv6 (scene text detection and recognition, 50 languages in a single model), PP-StructureV3 (PDF/image layout analysis with cell coordinates), PaddleOCR-VL-1.8 (a 0.9B document VLM combining PP-DocLayoutV4 layout analysis with region-level recognition), and PP-ChatOCR (key information extraction). Built on PaddlePaddle (Baidu's Python deep-learning framework), written primarily in Python, with inference support across NVIDIA GPUs, Intel CPUs, Kunlunxin XPU, and other accelerators.
**Chinese specificity:** PaddleOCR is Baidu's production-grade OCR and document-parsing suite, part of the PaddlePaddle ecosystem. It targets deployment on Kunlunxin (a Chinese domestic accelerator) alongside standard cloud and edge hardware.
**Western equivalent:** Tesseract (open source), EasyOCR (academic), Surya OCR (Datalab)
**Maturity:** Stable (★ 4374 on Gitee, 1120 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/paddlepaddle/PaddleOCR
---
