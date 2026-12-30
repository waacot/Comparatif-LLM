---
description: "Model routing, tier selection, LLM fallback, prompt caching, batch processing and cost optimization"
applyTo: "**/*.{py,ts,js,json,yaml,yml}"
---

# Implémentation du Model Routing

- Centraliser le routage dans un seul service.
- Utiliser des règles déterministes avant un classificateur LLM.
- Configurer les modèles dans un fichier de configuration, pas en dur.
- Prévoir des fallbacks sanitaires.
- Activer le cache uniquement pour les contextes réellement réutilisés.
- Utiliser le Batch API pour les traitements non interactifs.
- Valider les réponses critiques indépendamment du modèle.
- Mesurer qualité, coût, latence P95 et taux d'escalade.
