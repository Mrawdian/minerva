---
## unitreerobotics/unitree_robotskills
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 77/100
**Problem solved:** Enable Unitree humanoid and quadruped robots to execute complex multi-step manipulation and locomotion tasks using large language models and vision, without requiring task-specific training or data collection. Skills are structured as prompts and perception-driven tool functions that compose with LLM agents.
**How it works:** The repository contains 16 task skills organized as directories, each with a SKILL.md specification and Python tool implementations. Skills interface with Unitree robots (G1-D, R1-D, R1-7a) via the unitree_sdk2 (which uses DDS/CycloneDDS for communication); they accept natural-language instructions routed through Claude Code, Codex, DeepSeek, Qwen or other agent harnesses. Tools invoke robot control APIs, sensor fusion (depth/RGB cameras, proprioceptive feedback), and perception models (vision-language models for scene understanding, board game engines for logic). The framework is agnostic to the backing LLM; skills are tested against GPT-6 Astra, Claude 3.5+ , DeepSeek V4.1 Flash, Qwen 3.8 and similar models.
**Chinese specificity:** Unitree Robotics (宇树科技), based in Hangzhou, designs quadruped robots (Go2, B2, A1, B1, Go1) and humanoids (H1, G1) that form the hardware targets. The framework integrates with multiple LLMs common in the Chinese AI market (DeepSeek, Qwen, Claude), extending Unitree's existing open-source SDK ecosystem (unitree_sdk2, unitree_legged_sdk).
**Western equivalent:** LeRobot (Hugging Face), Isaac Lab (NVIDIA)
**Maturity:** Active (★ 370, 47 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_robotskills
---
