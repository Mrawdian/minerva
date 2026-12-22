---
## ByteDance/coap
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 51/100
**Problème résolu :** COAP réduit la consommation mémoire et le temps d'entraînement lors de l'optimisation basée sur les gradients en projetant les mises à jour de gradient dans un sous-espace de faible rang, tout en maintenant ou en améliorant la convergence sur les modèles de vision, de langage et multimodaux.
**Comment ça marche :** COAP est une bibliothèque d'optimisation d'entraînement basée sur PyTorch fournissant des remplaçants directs pour AdamW et Adafactor. La méthode utilise une projection de gradient consciente de la corrélation avec des rapports de rang configurables pour les couches matricielles et CNN, un paramètre d'intervalle de mise à jour et un facteur de reprojection. Elle est implémentée en Python et s'intègre aux boucles d'entraînement PyTorch standard ; des exemples sont fournis pour l'entraînement des modèles DDPM, ControlNet-SDXL et LLAMA.
**Spécificité chinoise :** ByteDance (Beijing) est une grande entreprise internet chinoise. Le dépôt ne cible aucun matériel ou chipset chinois spécifique ; il s'agit d'une méthode générale d'optimisation d'entraînement pour les modèles de langage et de vision entraînables en PyTorch.
**Équivalent occidental :** Techniques de compression de gradient PyTorch (Facebook/Meta), optimisation mémoire FSDP (Meta), DeepSpeed (Microsoft)
**Maturité :** Expérimental (mis à jour 2025-03)
**Langue :** Anglais
**Gitee :** https://gitee.com/ByteDance/coap
---
