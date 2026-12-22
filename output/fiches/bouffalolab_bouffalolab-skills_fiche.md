---
## bouffalolab/bouffalolab-skills
**Type:** Tool
**Domain:** IoT
**Relevance score:** 67/100
**Problem solved:** Automate structured triage interviews for Bouffalo chip WiFi power-consumption debugging by guiding customers through a priority-ranked questionnaire (P0/P1/P2 severity levels, 11 diagnostic modules) in multiple languages, generating multilingual markdown reports with completeness validation.
**How it works:** A skill package (SKILL.md format) designed for Claude Code, Codex, and other agent frameworks that support the SKILL.md specification. Each skill directory contains a SKILL.md descriptor with frontmatter, markdown report templates, survey terminology references, and example outputs. Installation occurs either via ChatGPT/Claude plugin marketplaces (registered in .claude-plugin/marketplace.json and .codex-plugin/) or manual copy to agent skills directories (~/.claude/skills/ or ~/.agents/skills/). The skill triggers automatically on task description or explicit invocation, launching a multilingual (Chinese, English, Japanese, Korean) interview flow that collects customer system state, reproduces issues, and outputs diagnostic reports.
**Chinese specificity:** Published by BouffaloLab, a Bouffalo Semiconductor subsidiary focused on WiFi and MCU solutions for the Chinese IoT market. The skill directly targets Bouffalo chip WiFi low-power debugging workflows, addressing support ticket triage for customers deploying Bouffalo SoCs.
**Western equivalent:** No known direct equivalent — specialized combination of agent-skill framework (SKILL.md format) for hardware troubleshooting with multilingual structured interview and report generation.
**Maturity:** Active (updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/bouffalolab/bouffalolab-skills
---
