# Comparatif des modèles LLM : Licences, Tarification au token et Efficacité (Décembre 2026)

Ce document présente une comparaison des principaux modèles LLM (**OpenAI, Anthropic, Google Gemini et alternatives majeures**) à fin décembre 2026, incluant leurs **modes de licence**, leur **tarification au token** et des **simulations mensuelles et annuelles** selon la consommation et l'efficacité.

---

## 1. Modes de licence et modèles de facturation

| Fournisseur / Famille | Type de licence | Modes de facturation disponibles | Particularités & options |
| :--- | :--- | :--- | :--- |
| **OpenAI** (GPT-6.x) | **Propriétaire** (API fermée) | • **Pay-as-you-go** (au token)<br>• **Abonnements SaaS** (ChatGPT Plus/Pro/Team/Enterprise) | • **Batch API** : **-50 %** (traitement sous 24h)<br>• **Prompt Caching** : -95 % sur l'input en cache<br>• **Long contexte** (> 272K tokens) : ×2 input / ×1,5 output |
| **Anthropic** (Claude 5.x) | **Propriétaire** (API fermée) | • **Pay-as-you-go** (au token)<br>• **Abonnements SaaS** (Claude Pro/Max/Team/Enterprise)<br>• Via AWS Bedrock / GCP Vertex | • **Batch API** : **-50 %**<br>• **Prompt Caching** : jusqu'à -97,5 % sur Fable 5.2<br>• **Fast Mode** : ×2 pour latence réduite<br>• **Résidence US** : +10 % ; Haiku 5.5 ×5 au-delà de 100K tokens |
| **Google** (Gemini 4 / 3.x) | **Propriétaire** (API fermée) | • **Free Tier** (données utilisées pour amélioration)<br>• **Pay-as-you-go** (AI Studio / Vertex AI)<br>• **Provisioned Throughput** (capacité dédiée) | • **Batch / Flex** : **-50 %**<br>• **Priority** : ×1,8<br>• **Caching** : 5 % du tarif input (écriture facturée 1,25× sur Gemini 4 à partir du 12/01/2027) |
| **xAI** (Grok 4.x) | **Propriétaire** (API fermée) | • **Pay-as-you-go** (au token)<br>• Abonnements X / SuperGrok | • **Batch API** : **-20 %**<br>• **Priority** : ×2 ; **Long contexte** (> 200K) : ×2 |
| **Mistral AI** (Large 4 / Small 4) | **Open-Weights** (*Mistral Ecosystem Open-Weight* / MIT modifié, ou Apache 2.0 selon modèles) | • **API La Plateforme** (au token)<br>• **Auto-hébergement** (coût GPU/infra, zéro redevance par token) | • **Batch API** : **-50 %**<br>• Souveraineté & portabilité totale (cloud privé ou on-premise) |
| **DeepSeek** (V4-Pro / V4.1 Flash) | **Open-Weights** (MIT / Open-Weight) | • **API DeepSeek** (au token)<br>• **Auto-hébergement** (infra GPU) | • **Pas de Batch API**, mais **-50 % en heures creuses** (*off-peak*)<br>• Tarif de cache le plus bas du marché |
| **Meta** (Llama 4) / **Alibaba** (Qwen) | **Open-Weights** (*Llama Community License* / Apache 2.0) | • Pas d'API directe éditeur<br>• **Cloud tiers** (Together, Groq, Bedrock, Azure) au token ou **GPU dédié** | • Idéal à très haut volume sur GPU dédiés pour lisser le coût marginal |

---

## 2. Tarifs comparés au million de tokens (Standard Pay-as-you-go)

*Tarifs publics en USD par 1 million de tokens (relevés fin décembre 2026) :*

| Catégorie | Fournisseur | Modèle | Input / 1M | Input en cache / 1M | Output / 1M | Contexte max |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Frontier** *(Raisonnement complexe, R&D)* | OpenAI | **GPT-6.3 Astra** | $8,00 | $0,40 | $40,00 | 1,05M |
| | Anthropic | **Claude Fable 5.2** | $8,00 | $0,20 | $40,00 | 1M |
| | Google | **Gemini 4 Carbon** | $4,00 | $0,20 | $20,00 | 1M |
| | Anthropic | **Claude Opus 5.5** | $4,00 | $0,20 | $20,00 | 1M |
| **Workhorse** *(Production, code, agents)* | Google | **Gemini 4 Neon** | $3,00 | $0,15 | $15,00 | 1M |
| | OpenAI | **GPT-6.2 Sol** | $2,00 | $0,10 | $10,00 | 1,05M |
| | Anthropic | **Claude Sonnet 5.5** | $2,00 | $0,10 | $10,00 | 1M |
| | xAI | **Grok 4.7** | $2,00 | $0,50 | $6,00 | 500K |
| | Google | **Gemini 4 Hydrogen** | $1,50 | $0,075 | $7,50 | 1M |
| **Intermédiaire / Valeur** | DeepSeek | **DeepSeek V4-Pro** *(pic / creux)* | $1,32 / $0,66 | $0,044 | $3,96 / $1,98 | — |
| | xAI | **Grok 4.3** | $1,25 | $0,20 | $2,50 | 1M |
| | OpenAI | **GPT-6.1 Terra** | $1,00 | $0,05 | $5,00 | 1,05M |
| | Google | **Gemini 3.8 Flash** *(jusqu'au 31/12/26)* | $0,75 *(→$1,50)* | $0,075 | $3,75 *(→$7,50)* | 1M |
| | Mistral | **Mistral Large 4** | $0,70 | $0,07 | $2,10 | — |
| **Haut Volume / Économique** | DeepSeek | **DeepSeek V4.1 Flash** *(pic / creux)* | $0,30 / $0,15 | $0,006 | $1,20 / $0,60 | — |
| | Mistral | **Mistral Small 4** | $0,15 | — | $0,60 | — |
| | OpenAI | **GPT-6 Luna** | $0,10 | $0,01 | $0,50 | 1,05M |
| | Anthropic | **Claude Haiku 5.5** *(≤100K)* | $0,10 | $0,01 | $0,50 | 1M |
| | Google | **Gemini 2.5 Flash-Lite** | $0,10 | $0,01 | $0,40 | 1M |

---

## 3. Simulations de coûts par mois et par an selon la consommation

Hypothèse standard représentative d'applications en production (RAG, chatbots, génération de code) : **80 % de tokens en entrée (Input)** et **20 % de tokens en sortie (Output)**, au tarif standard **sans cache ni batch**.

* **Profil Léger (Startup / Prototype) :** **10 M tokens/mois** (8 M In + 2 M Out) → **120 M/an**
* **Profil PME / Agents :** **100 M tokens/mois** (80 M In + 20 M Out) → **1,2 Md/an**
* **Profil Entreprise (Haut volume) :** **1 Md tokens/mois** (800 M In + 200 M Out) → **12 Md/an**

| Modèle | Profil Léger (10M/mois)<br>*Mois / An* | Profil PME (100M/mois)<br>*Mois / An* | Profil Entreprise (1Md/mois)<br>*Mois / An* |
| :--- | :---: | :---: | :---: |
| **GPT-6.3 Astra** / **Claude Fable 5.2** | $144 / **$1 728** | $1 440 / **$17 280** | $14 400 / **$172 800** |
| **Gemini 4 Carbon** / **Claude Opus 5.5** | $72 / **$864** | $720 / **$8 640** | $7 200 / **$86 400** |
| **GPT-6.2 Sol** / **Claude Sonnet 5.5** | $36 / **$432** | $360 / **$4 320** | $3 600 / **$43 200** |
| **Grok 4.7** | $28 / **$336** | $280 / **$3 360** | $2 800 / **$33 600** |
| **Gemini 4 Hydrogen** | $27 / **$324** | $270 / **$3 240** | $2 700 / **$32 400** |
| **DeepSeek V4-Pro** *(heures de pic)* | $18,48 / **$222** | $185 / **$2 218** | $1 848 / **$22 176** |
| **Mistral Large 4** | $9,80 / **$118** | $98 / **$1 176** | $980 / **$11 760** |
| **DeepSeek V4.1 Flash** *(pic / creux)* | $4,80 / **$58** *(ou $29)* | $48 / **$576** *(ou $288)* | $480 / **$5 760** *(ou $2 880)* |
| **GPT-6 Luna** / **Claude Haiku 5.5** | $1,80 / **$22** | $18 / **$216** | $180 / **$2 160** |
| **Gemini 2.5 Flash-Lite** | $1,60 / **$19** | $16 / **$192** | $160 / **$1 920** |

### Impact des optimisations (Caching + Batch)
* **Prompt Caching seul (80 % hit) :** réduit le coût total d'environ **-30 %** sur les modèles Frontier et jusqu'à **-50 %** sur les workloads très riches en contexte.
* **Batch API (traitement asynchrone) :** divise la facture par **2** (**-50 %**) chez OpenAI, Anthropic, Google et Mistral.

---

## 4. Efficacité réelle et rapport Qualité / Prix

1. **Performance brute (Benchmarks fin 2026) :**
   * **Claude Fable 5.2** domine le génie logiciel complexe (*FrontierSWE* 69,9 %, *FrontierMath* 95,1 %), suivi de près par **GPT-6.3 Astra**.
   * **Gemini 4 Carbon** offre un raisonnement proche du top niveau à **50 % du prix** ($4/$20 vs $8/$40), avec multimodalité native.
   * **Grok 4.7** ($2/$6) et **DeepSeek V4-Pro** ($0,66/$1,98 off-peak) offrent le meilleur ratio sur les tâches à fort volume d'output.

2. **Coût caché des *Thinking / Reasoning Tokens* :**
   Les tokens de réflexion internes sont facturés **au tarif Output**.

3. **Différence de Tokenization :**
   Le tokenizer récent d'Anthropic produit environ **30 % de tokens supplémentaires** sur un même texte par rapport à certains concurrents.

4. **Stratégie recommandée (*Model Routing*) :**
   * **80 % du trafic** → **Gemini 2.5 Flash-Lite**, **GPT-6 Luna**, **Claude Haiku 5.5** ou **DeepSeek V4.1 Flash**.
   * **15 % du trafic** → **Mistral Large 4**, **GPT-6.2 Sol**, **Claude Sonnet 5.5** ou **Gemini 4 Hydrogen**.
   * **5 % du trafic** → **Claude Fable 5.2**, **GPT-6.3 Astra** ou **Gemini 4 Carbon**.

## Protocole de test du Model Routing

Installez la dépendance Python dans un environnement isolé :

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Exécutez les 12 cas simulés et générez les rapports :

```bash
.venv/bin/python tests/test_model_routing.py \
  --config config/model-routing.yaml \
  --cases tests/model_routing_testcases.yaml \
  --report tests/report_model_routing.html
```

La commande produit :

* `tests/report_model_routing.html` : rapport lisible.
* `tests/report_model_routing.json` : données structurées.

Les métriques sans consommation réelle sont explicitement marquées `usage_source: simulated`. Pour intégrer des mesures réelles, fournissez un fichier JSON normalisé :

```bash
.venv/bin/python tests/test_model_routing.py \
  --config config/model-routing.yaml \
  --cases tests/model_routing_testcases.yaml \
  --provider-results tests/provider-results.example.json \
  --report tests/report_model_routing.html
```

Le format d'entrée réel est décrit par `tests/provider-results.example.json`. Il doit contenir les tokens d'entrée, de sortie, de raisonnement, les tokens en cache, la latence, le coût, le score de qualité et le modèle réellement sélectionné.
