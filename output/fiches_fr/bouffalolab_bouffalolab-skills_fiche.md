---
## bouffalolab/bouffalolab-skills
**Type :** Tool
**Domaine :** IoT
**Score de pertinence :** 67/100
**Problème résolu :** Automatiser les entretiens de triage structurés pour le débogage de consommation d'énergie WiFi des puces Bouffalo en guidant les clients à travers un questionnaire hiérarchisé par priorité (niveaux de gravité P0/P1/P2, 11 modules diagnostiques) en plusieurs langues, générant des rapports markdown multilingues avec validation de complétude.
**Comment ça marche :** Un paquet de compétences (format SKILL.md) conçu pour Claude Code, Codex et d'autres frameworks d'agents supportant la spécification SKILL.md. Chaque répertoire de compétences contient un descripteur SKILL.md avec frontmatter, modèles de rapports markdown, références de terminologie d'enquête et exemples de résultats. L'installation se fait soit via les marchés de plugins ChatGPT/Claude (enregistrés dans .claude-plugin/marketplace.json et .codex-plugin/) ou copie manuelle dans les répertoires de compétences d'agents (~/.claude/skills/ ou ~/.agents/skills/). La compétence se déclenche automatiquement sur la description de tâche ou l'invocation explicite, lançant un flux d'entretien multilingue (chinois, anglais, japonais, coréen) qui collecte l'état du système client, reproduit les problèmes et génère des rapports diagnostiques.
**Spécificité chinoise :** Publié par BouffaloLab, une filiale de Bouffalo Semiconductor spécialisée dans les solutions WiFi et MCU pour le marché IoT chinois. La compétence cible directement les flux de débogage WiFi faible consommation des puces Bouffalo, traitant le triage des tickets de support pour les clients déployant des SoC Bouffalo.
**Équivalent occidental :** Aucun équivalent direct connu — combinaison spécialisée du framework de compétences d'agent (format SKILL.md) pour le dépannage matériel avec entretien structuré multilingue et génération de rapports.
**Maturité :** Actif (mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/bouffalolab/bouffalolab-skills
---
