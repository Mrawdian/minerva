---
## unitreerobotics/unitree_robotskills
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 77/100
**Problème résolu :** Permettre aux robots humanoïdes et quadrupèdes Unitree d'exécuter des tâches complexes de manipulation et de locomotion multi-étapes en utilisant des modèles de langage volumineux et la vision, sans nécessiter d'entraînement spécifique aux tâches ni de collecte de données. Les compétences sont structurées comme des invites et des fonctions d'outils pilotées par la perception qui se composent avec des agents LLM.
**Comment ça marche :** Le référentiel contient 16 compétences de tâches organisées en répertoires, chacun avec une spécification SKILL.md et des implémentations d'outils Python. Les compétences interfacent avec les robots Unitree (G1-D, R1-D, R1-7a) via le unitree_sdk2 (qui utilise DDS/CycloneDDS pour la communication) ; elles acceptent les instructions en langage naturel acheminées via Claude Code, Codex, DeepSeek, Qwen ou d'autres harnais d'agents. Les outils invoquent les API de contrôle robotique, la fusion de capteurs (caméras de profondeur/RGB, retour proprioceptif) et les modèles de perception (modèles vision-langage pour la compréhension de scène, moteurs de jeux de plateau pour la logique). Le framework est agnostique par rapport au LLM de base ; les compétences sont testées contre GPT-6 Astra, Claude 3.5+, DeepSeek V4.1 Flash, Qwen 3.8 et modèles similaires.
**Spécificité chinoise :** Unitree Robotics (宇树科技), basée à Hangzhou, conçoit des robots quadrupèdes (Go2, B2, A1, B1, Go1) et des humanoïdes (H1, G1) qui forment les cibles matérielles. Le framework s'intègre avec plusieurs LLM courants sur le marché IA chinois (DeepSeek, Qwen, Claude), étendant l'écosystème SDK open-source existant d'Unitree (unitree_sdk2, unitree_legged_sdk).
**Équivalent occidental :** LeRobot (Hugging Face), Isaac Lab (NVIDIA)
**Maturité :** Actif (★ 370, 47 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_robotskills
---
