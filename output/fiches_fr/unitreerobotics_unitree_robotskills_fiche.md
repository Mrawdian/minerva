---
## unitreerobotics/unitree_robotskills [MODIFIÉ]
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 77/100
**Problème résolu :** Permettre aux robots humanoïdes et quadrupèdes Unitree (R1-D, R1-7a, G1-D) d'exécuter des tâches complexes de manipulation et de navigation en chaînant la perception basée sur la vision avec des appels de modèles LLM/raisonnement, sans nécessiter de données d'entraînement spécifiques aux tâches ni d'ajustement fin de modèle.
**Comment ça marche :** Un framework basé sur les compétences où chaque tâche (peinture, échecs, assemblage de sandwich, pliage de tissu, etc.) est définie par une spécification SKILL.md et des implémentations d'outils Python/C++ qui interfacent avec les kits SDK des robots Unitree (contrôle de bras, actionnement de pince, odomètrie roue, caméras embarquées). Les compétences composent des modules de perception (segmentation d'image, estimation de pose via API vision LLM), logique de planification (génération de trait/trajectoire, analyse d'état d'échiquier) et commandes robot bas niveau. Prend en charge plusieurs backends LLM (GPT-6 Astra, Claude, DeepSeek, Qwen) via des harnais d'agent (Claude Code, DeepSeek-Harness, Codex) qui appellent des API d'outils exposées par chaque compétence.
**Spécificité chinoise :** Hébergé sur GitHub par Unitree Robotics, fabricant de robots à pattes basé à Pékin. Le projet met en avant les plateformes matérielles des séries R et G d'Unitree mais n'a aucune dépendance obligatoire vis-à-vis de puces informatiques chinoises ou de services cloud ; les backends de modèle incluent à la fois des alternatives chinoises (DeepSeek, Qwen) et occidentales (GPT, Claude).
**Équivalent occidental :** Aucun équivalent direct connu — combinaison spécifique de framework de tâche IA incarnée + SDK robot fournisseur + abstraction backend multi-modèles ciblant les plateformes humanoïdes/quadrupèdes.
**Maturité :** Actif (★ 369, 47 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_robotskills
---
