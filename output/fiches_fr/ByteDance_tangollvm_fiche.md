---
## ByteDance/tangollvm
**Type :** Tool
**Domaine :** Embarqué
**Score de pertinence :** 60/100
**Problème résolu :** Activer les optimisations du compilateur LLVM (LTO, PGO) et la génération de code avancée pour les binaires Go sans introduire de dépendances runtime LLVM. Fournit l'abaissement IR LLVM conscient de Go, la gestion ABI et le support GC via une branche LLVM corrigée intégrée à la distribution Tango Go de ByteDance.
**Comment ça marche :** TangoLLVM est une branche du monorepo LLVM (C++) qui ajoute des passes spécifiques à Go et la génération de code : support de la convention d'appel ABIInternal, motifs de croissance de pile/morestack, utilitaires GC/statepoint, et une API C minimale (llvm-c/TangoLLVM.h) consommée par le frontal compilateur Go de Tango. Le pipeline abaisse SSA Go à IR LLVM, compile en objets relocalisables ELF/MachO, et fusionne les résultats avec les sorties de la chaîne d'outils Go standard. La construction nécessite une chaîne d'outils C++17, CMake ≥3.20, et Ninja ; cible actuellement Linux/amd64 natif.
**Spécificité chinoise :** Hébergé sur Gitee/GitHub par ByteDance ; aucune spécificité particulièrement chinoise au-delà de l'auteur.
**Équivalent occidental :** LLVM upstream (llvm.org), optimisations du backend du compilateur Go dans gc upstream, extensions du compilateur Cilk
**Maturité :** Actif (mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/ByteDance/tangollvm
---
