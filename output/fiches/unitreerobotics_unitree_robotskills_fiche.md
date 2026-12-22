---
## unitreerobotics/unitree_robotskills [MODIFIÉ]
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 77/100
**Problem solved:** Enable Unitree humanoid and quadrupedal robots (R1-D, R1-7a, G1-D) to execute complex manipulation and navigation tasks by chaining vision-based perception with LLM/reasoning model calls, without requiring task-specific training data or model fine-tuning.
**How it works:** A skill-based framework where each task (painting, chess, sandwich assembly, cloth folding, etc.) is defined by a SKILL.md specification and Python/C++ tool implementations that interface with Unitree robot SDKs (arm control, gripper actuation, wheel odometry, onboard cameras). Skills compose perception modules (image segmentation, pose estimation via LLM vision APIs), planning logic (stroke/trajectory generation, board state parsing), and low-level robot commands. Supports multiple LLM backends (GPT-6 Astra, Claude, DeepSeek, Qwen) via agent harnesses (Claude Code, DeepSeek-Harness, Codex) that call tool APIs exposed by each skill.
**Chinese specificity:** Hosted on GitHub by Unitree Robotics, a Beijing-based legged robot manufacturer. The project showcases Unitree's R-series and G-series hardware platforms but has no mandatory dependency on Chinese chipsets or cloud services; model backends include both Chinese (DeepSeek, Qwen) and Western (GPT, Claude) alternatives.
**Western equivalent:** No known direct equivalent — specific combination of embodied AI task framework + vendor robot SDK + multi-model backend abstraction targeting humanoid/quadrupedal platforms.
**Maturity:** Active (★ 369, 47 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_robotskills
---
