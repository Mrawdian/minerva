---
## unitreerobotics/unitree_robotskills
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 77/100
**Problem solved:** Enable Unitree humanoid and quadruped robots to perform complex manipulation and navigation tasks by integrating language-model agents with real-time robot control APIs, eliminating the need for per-task data collection or model fine-tuning.
**How it works:** A skill consists of a task description file (SKILL.md) and Python code exposing tool functions that an LLM agent can call. Each skill wraps unitree_sdk2 (Unitree's proprietary SDK using DDS/CycloneDDS for robot control) to send motion commands to R1-D, R1-7a, or G1-D humanoids and G1-D quadrupeds. The framework is model-agnostic: users connect any agent harness (Codex, Claude Code, DeepSeek-Harness) to the skills, and the agent orchestrates robot actions. Skills are written in Python and tested on physical robots.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) develops the R1-D, R1-7a and G1-D humanoid robots and B2 quadruped, all controlled via the company's proprietary unitree_sdk2 and DDS middleware.
**Western equivalent:** PyRobot (Facebook/Meta), Stretch-ROS (Hello Robot), Mobile-Manipulation-Kit (CMU), None — most Western robot manipulation SDKs do not natively integrate LLM agents for zero-shot task execution at this level of integration.
**Maturity:** Active (★ 370, 47 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_robotskills
---
