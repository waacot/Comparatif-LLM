# Règles de routage LLM

- Utiliser la stratégie 80/15/5 comme politique par défaut.
- Ne jamais appeler un modèle Frontier pour une tâche simple.
- Utiliser Gemini 2.5 Flash-Lite, GPT-6 Luna ou Claude Haiku pour les tâches économiques.
- Utiliser GPT-6.2 Sol, Claude Sonnet ou Mistral Large pour l'analyse et le code standard.
- Utiliser GPT-6.3 Astra, Claude Fable ou Gemini 4 Carbon uniquement pour les tâches complexes.
- Prévoir un fallback vers un modèle du niveau inférieur.
- Ne jamais exposer les clés API dans le code ou les fichiers versionnés.
- Instrumenter chaque requête : niveau, modèle, latence, tokens et coût.
