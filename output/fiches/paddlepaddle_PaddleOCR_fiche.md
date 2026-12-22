---
## paddlepaddle/PaddleOCR
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 72/100
**Problem solved:** Extract text and document structure from PDFs and images into machine-readable formats (JSON/Markdown) suitable for LLM pipelines and document parsing workflows. Provides multilingual OCR and layout analysis as a unified library, eliminating the need to chain separate closed-source or single-language tools.
**How it works:** PaddleOCR is a Python/C++ inference library built on PaddlePaddle (Baidu's deep-learning framework). Core models: PP-OCRv6 (text detection and recognition, 100+ languages via unified model), PaddleOCR-VL-1.8 (0.9B multimodal VLM for document parsing with layout analysis via PP-DocLayoutV4), and PP-StructureV3 (structure-aware PDF/image-to-JSON conversion). Supports CPU inference on x86/ARM and accelerators (NVIDIA GPU, Intel XPU, Kunlunxin XPU). Models are quantized and optimized for edge/cloud deployment.
**Chinese specificity:** PaddleOCR is part of the PaddlePaddle (飞桨) ecosystem, Baidu's open-source deep-learning framework. The project integrates with Chinese cloud services and is widely adopted in Chinese LLM and RAG ecosystems (Dify, RAGFlow, Cherry Studio); it also adds native support for Chinese minority scripts (Tibetan, Uyghur, Mongolian, Zhuang, Bai, Yi) and is optimized for Kunlunxin XPU (a Chinese AI accelerator).
**Western equivalent:** Tesseract (open source), EasyOCR (open source), PaddleOCR's document parsing counterparts in document AI: Hugging Face Transformers with Vision transformers, Azure Document Intelligence / Google Document AI
**Maturity:** Stable (★ 4374 on Gitee, 1120 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/paddlepaddle/PaddleOCR
---
