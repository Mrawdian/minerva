---
## sophgo/ramdisk
**Type :** Board Support Package
**Domaine :** Embarqué
**Score de pertinence :** 53/100
**Problème résolu :** Fournit un framework de configuration rootfs personnalisable pour les SoCs de vision CV18xx, permettant la compilation croisée et l'assemblage de système de fichiers spécifique au périphérique par fusion de fichiers dépendant de la plateforme basée sur des superpositions.
**Comment ça marche :** Le dépôt contient des en-têtes et des bibliothèques de précompilation pour la compilation croisée, un répertoire cible avec des sous-dossiers communs et de superposition pour la configuration du système de fichiers, des outils (scripts et binaires) pour la génération rootfs, et des fichiers de configuration au format txt (listes de fichiers) et au format ITS (génération d'image ITB). Il cible les SoCs de vision CV180x et CV181x de Sophgo construits sur des cœurs RISC-V T-Head C906, avec Cortex-A53 ARM présent également dans certaines variantes. Aucun langage de programmation spécifique n'est mis en évidence ; la configuration est basée sur du texte.
**Spécificité chinoise :** Sophgo (Beijing, fabless) a conçu les SoCs de vision CV180x/CV181x que cette configuration rootfs cible ; ces puces intègrent des cœurs RISC-V T-Head et sont utilisées dans des cartes de production telles que Milk-V Duo.
**Équivalent occidental :** Buildroot (Linux Foundation), Yocto Project (Linux Foundation), OpenEmbedded (communauté indépendante)
**Maturité :** Actif (★ 1, 12 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/ramdisk
---
