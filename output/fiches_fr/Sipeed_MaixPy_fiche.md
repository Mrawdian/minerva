---
## Sipeed/MaixPy
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 47/100
**Problème résolu :** Fournir une interface de programmation basée sur Python pour la vision IA embarquée sur systèmes embarqués à ressources limitées (cartes MaixCAM avec SoCs K210/v831/plus récents), fournie avec entraînement de modèles (MaixHub) et un IDE (MaixVision) pour réduire les frictions de développement de l'entraînement au déploiement.
**Comment ça marche :** MaixPy est un framework Python encapsulant les liaisons C/C++ pour le matériel MaixCAM de Sipeed (K210, v831, MaixCAM2 avec SoC non spécifié). Les modules principaux exposent la caméra, l'affichage, l'UART, l'inférence de réseau de neurones (via format de modèle .mud) et le traitement audio. Le projet inclut l'IDE MaixVision (station de travail de bureau), le service d'entraînement cloud MaixHub et un SDK C/C++ parallèle avec APIs identiques. Les cibles matérielles sont les cartes propriétaires de Sipeed ; les protocoles standards utilisés sont l'UART pour la communication série.
**Spécificité chinoise :** Développé par Sipeed, une entreprise de l'écosystème des semiconducteurs chinois spécialisée dans la conception de matériel RISC-V et IA embarquée. Les cartes MaixCAM utilisent Kendryte K210 (NPU RISC-V) et v831 (génération plus ancienne) ; les variantes plus récentes utilisent des SoCs non spécifiés. MaixHub s'intègre avec l'infrastructure d'entraînement de Sipeed. Aucune intégration avec WeChat, Alipay ou Baidu Cloud n'est mentionnée ; l'accent est mis sur la verticalisation du matériel plutôt que sur l'intégration de services cloud.
**Équivalent occidental :** OpenMV (ARM Cortex-M), Edge Impulse SDK (ML embarqué générique), TensorFlow Lite Micro (Fondation TensorFlow) — bien que MaixPy se différencie en couplant une plateforme matérielle propriétaire, un service d'entraînement cloud et un IDE.
**Maturité :** Actif (★ 2, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Sipeed/MaixPy
---
