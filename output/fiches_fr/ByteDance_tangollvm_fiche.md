---
## ByteDance/tangollvm
**Type :** Tool
**Domaine :** Embarqué
**Score de pertinence :** 60/100
**Problème résolu :** Activer les optimisations basées sur LLVM (LTO, PGO) pour la compilation Go en fournissant un fork LLVM avec les conventions d'appel ABIInternal spécifiques à Go, le support GC/statepoint et les modèles d'appels d'exécution. Cela établit un pont entre la distribution Tango Go de ByteDance et l'infrastructure du compilateur LLVM.
**Comment ça marche :** TangoLLVM est un fork du monodépôt LLVM en amont avec des améliorations orientées Go : support de la convention d'appel ABIInternal de Go dans CodeGen, utilitaires d'exécution Go (croissance de pile, barriers d'écriture), passes GC/statepoint, et une petite API C (llvm-c/TangoLLVM.h) consommée par l'interface frontale Tango Go. Le pipeline abaisse l'IR SSA Go vers l'IR LLVM, compile en objets relocalisables ELF/MachO, puis fusionne avec les sorties de la chaîne d'outils Go standard. Écrit en C++ (standard LLVM) ; nécessite CMake ≥3.20, Ninja et une chaîne d'outils C++17 ; cible actuellement Linux/x86-64 natif.
**Spécificité chinoise :** ByteDance (Pékin), une grande entreprise internet chinoise, a développé ceci comme l'épine dorsale LLVM de Tango, sa distribution Go améliorée. Le projet cible l'intégration avec l'infrastructure du compilateur Go interne de ByteDance et la chaîne d'outils.
**Équivalent occidental :** LLVM (Fondation LLVM), compilateur Go en amont (Google)
**Maturité :** Actif (mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/ByteDance/tangollvm
---
