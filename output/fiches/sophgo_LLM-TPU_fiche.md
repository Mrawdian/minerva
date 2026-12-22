---
## sophgo/LLM-TPU
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 75/100
**Problem solved:** Deploy mainstream generative AI models (LLM, VLM, text-to-speech, embedding) on Sophgo BM1684X/BM1688 TPU inference SoCs without manual kernel optimization. The toolkit automates model conversion from HuggingFace weights to bmodel format and provides reference inference code.
**How it works:** LLM-TPU comprises a model compiler (llm_convert.py) that converts PyTorch/HuggingFace models to Sophgo's bmodel binary format, a TPU inference runtime for BM1684X/BM1688 (ARM Cortex-A cores), and dual-language (Python/C++) reference implementations for dozens of models. It supports quantization (AWQ, GPTQ), dynamic shape compilation, KV-Cache optimization, and multi-chip parallelism. The project includes pre-compiled model binaries for download, reducing compilation overhead.
**Chinese specificity:** Sophgo is a Beijing-headquartered fabless chip company that designs the BM1684X and BM1688 TPU inference SoCs (featuring ARM Cortex-A processors) on which this toolkit runs; it also supports CV186X vision SoCs built on T-Head RISC-V cores. The project is officially maintained by Sophgo and targets deployment on these proprietary Sophgo accelerators.
**Western equivalent:** ONNX Runtime (Microsoft), TensorFlow Lite / LiteRT (Google), TVM (Apache Software Foundation), MediaPipe (Google)
**Maturity:** Active (★ 325, 61 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/LLM-TPU
---
