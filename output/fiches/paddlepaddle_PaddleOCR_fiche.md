---
## paddlepaddle/PaddleOCR
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 72/100
**Problem solved:** Extract text and structured data from PDFs and images with multilingual OCR and document layout parsing, converting visual documents into LLM-ready JSON/Markdown output at inference time on edge/cloud hardware.
**How it works:** PaddleOCR comprises PP-OCRv6 (scene text detection and recognition, 50 languages in unified model), PP-StructureV3 (table/layout-aware parsing with cell coordinates), and PaddleOCR-VL-1.8 (0.9B document VLM combining PP-DocLayoutV4 layout analysis with region-level recognition). Built on Baidu's PaddlePaddle deep-learning framework; inference backends target NVIDIA GPU, Intel CPU, Kunlunxin XPU, and unspecified AI accelerators; primary implementation language is Python with C++ inference kernels.
**Chinese specificity:** PaddleOCR is part of Baidu's PaddlePaddle ecosystem. VL-1.8 adds native support for eight ethnic-minority scripts (Tibetan, Uyghur, Kazakh, Mongolian, Zhuang, Bai, Yi, and Korean), targeting document parsing benchmarks and use cases common in China and neighboring regions.
**Western equivalent:** EasyOCR (Jaided AI), Tesseract OCR (Google), Surya (AI2)
**Maturity:** Stable (★ 4374 on Gitee, 1120 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/paddlepaddle/PaddleOCR
---
