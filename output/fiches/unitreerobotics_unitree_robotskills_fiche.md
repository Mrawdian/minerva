---
## unitreerobotics/unitree_robotskills
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 77/100
**Problem solved:** Enable Unitree humanoid and mobile-base robots (R1-D, R1-7a, G1-D) to autonomously execute complex manipulation and navigation tasks by composing LLM-based agents with low-level robot control primitives, without requiring task-specific model training or data collection.
**How it works:** A skill consists of a Markdown specification (SKILL.md) defining task semantics, tool signatures and expected LLM responses, plus Python code implementing those tools (gripper control, vision inference, motion planning). An external LLM agent (Claude, GPT, DeepSeek, Qwen) calls the skill's tools; the skill modules interface with Unitree robots via the unitree_sdk2 DDS middleware. Sixteen released skills cover navigation, manipulation (painting, assembly, tidying, folding), and real-time arm control across R1-D dual-arm humanoid, R1-7a seven-DOF arm platform and G1-D mobile base.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures humanoid robots (H1, G1), mobile bases (Go2, B2) and dexterous arms (Z1). This framework is a first-party skill library for Unitree's own robots and does not target third-party platforms.
**Western equivalent:** Isaac Lab (NVIDIA), LeRobot (Hugging Face)
**Maturity:** Active (★ 370, 47 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_robotskills
---
