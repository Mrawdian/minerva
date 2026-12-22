---
## paddlepaddle/PaddleOCR
**Type:** Library
**Domain:** Robotics
**Relevance score:** 72/100
**Problem solved:** Convert PDF documents and images into structured, LLM-ready data (JSON/Markdown) for RAG and agentic applications. Provide multilingual OCR (100+ languages) and document layout analysis with high accuracy and low computational footprint for edge deployment.
**How it works:** PaddleOCR comprises PP-OCRv6 (text detection and recognition across 50 languages in a single model), PaddleOCR-VL-1.8 (0.9B document VLM combining PP-DocLayoutV4 layout analysis with region-level recognition and multi-page post-processing), and PP-StructureV3 (fine-grained coordinate extraction including table cells). Built on PaddlePaddle (a Baidu deep-learning framework similar to PyTorch), it supports inference on NVIDIA GPU, Intel CPU, Kunlunxin XPU, and other AI accelerators; outputs Markdown or JSON. Core dependencies are neural network models and document structure parsers.
**Chinese specificity:** Developed by Baidu as part of its PaddlePaddle ecosystem; native support for eight ethnic-minority scripts (Tibetan, Uyghur, Kazakh, Mongolian, Zhuang, Bai, Yi, Korean) reflects prioritization of Chinese linguistic diversity. Integrations with Dify (Chinese open-source LLM application platform) and RAGFlow (Baidu-affiliated) indicate embedding in the Chinese AI agent ecosystem.
**Western equivalent:** Tesseract OCR (open-source text recognition), LayoutLM/DocLayNet (document structure understanding), EasyOCR (multilingual recognition engine)
**Maturity:** Stable (★ 4374, 1120 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/paddlepaddle/PaddleOCR
---
