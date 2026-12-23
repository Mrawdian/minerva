---
## unitreerobotics/unitree_robotskills [UPDATED]
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 77/100
**Problem solved:** Enable Unitree humanoid and quadruped robots to execute high-level manipulation and navigation tasks autonomously by composing reusable skill modules that interface with large language models and agent harnesses, eliminating the need for per-task data collection or model retraining.
**How it works:** The repository consists of 16 skill modules (each containing a SKILL.md specification and Python/C++ implementation code) that expose robot capabilities (navigation, vision, arm control, gripper control) as callable tools for LLM-based agents (DeepSeek, Claude, GPT, Qwen). Each skill wraps Unitree's SDK (unitree_sdk2 over DDS for newer robots, unitree_legged_sdk over UDP for older ones) and uses vision models and planning algorithms to decompose natural-language tasks into sequences of primitive robot actions. The skills are tested on Unitree R1-D (humanoid), R1-7a (7-DOF arm), and G1-D (humanoid) robots.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures humanoid and quadruped robots including the G1, R1-D, and R1-7a models; this repository is Unitree's official skill library for its own robot hardware and proprietary SDKs.
**Western equivalent:** LeRobot (Hugging Face) — open-source robot learning and control framework (Hugging Face), Isaac Lab (NVIDIA) — robot simulation and policy training for NVIDIA-supported hardware (NVIDIA)
**Maturity:** Active (★ 371, 47 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_robotskills
---
