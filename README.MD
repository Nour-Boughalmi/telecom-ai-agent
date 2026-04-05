# 📡 Telecom AI Agent

Un assistant agent IA spécialisé en télécommunications — analyse réseau, diagnostic d'incidents, prédiction du churn et génération de configurations 5G.



---

## Demo

![Demo](docs/demo.gif)

> L'agent comprend les questions en langage naturel, choisit automatiquement les bons outils, et répond comme un expert réseau.

---

## Fonctionnalités

- **Analyse KPIs réseau** — disponibilité, latence, débit, alertes par région
- **Diagnostic d'incidents** — root cause analysis et actions correctives
- **Prédiction du churn** — segmentation client et offres de rétention
- **Génération de config 5G** — configuration automatique de nœuds gNodeB
- **Base de connaissances RAG** — recherche sémantique dans tes documents télécom (3GPP, runbooks, procédures)

---

## Architecture

```
utilisateur
    ↓
main.py          ← interface Streamlit (chat web)
    ↓
agent/agent.py   ← boucle ReAct : LLM + décision outil
    ↓                    ↓
API Groq/        agent/tools.py   ← outils télécom métier
            ↓
                 rag/pipeline.py  ← RAG ChromaDB (docs internes)
                       ↓
                 data/docs/       ← tes PDFs / TXTs télécom
```

### Flux d'une requête

```
"Diagnostique le ticket INC-4521"
    → L'agent envoie au LLM avec la liste des outils
    → Le LLM décide : diagnose_incident(ticket_id="INC-4521")
    → Python exécute la fonction → retourne root cause + actions
    → Le LLM formule la réponse finale en langage naturel
    → Streamlit affiche la réponse
```

### Stack technique

| Composant | Technologie |
|---|---|
| Interface | Streamlit |
| LLM | Llama 3.3 70B via Groq  |
| Agent loop | ReAct pattern (tool calling natif) |
| RAG | ChromaDB + SentenceTransformers |
| Embeddings | all-MiniLM-L6-v2 |
| Langage | Python 3.11 |

---

## Structure du projet

```
telecom-agent/
├── main.py              # Interface Streamlit
├── agent/
│   ├── __init__.py
│   ├── agent.py         # Boucle agent + system prompt
│   └── tools.py         # Outils télécom + définitions JSON
├── rag/
│   ├── __init__.py
│   └── pipeline.py      # Ingestion docs + recherche sémantique
├── data/
│   └── docs/            # Dépose ici tes PDFs/TXTs télécom
├── .env.example         # Modèle de configuration
├── requirements.txt
├── environment.yml
└── README.md
```

---

## Installation

### Prérequis

- Python 3.11
-Conda ou Pip
- Un compte [Groq](https://console.groq.com) (gratuit) 

### Avec Conda 

```bash
# Cloner le projet
git clone https://github.com/Boughalmi-Nour/telecom-ai-agent.git
cd telecom-ai-agent

# Créer et activer l'environnement
conda env create -f environment.yml
conda activate telecom-agent

# Configurer les clés API
cp .env.example .env
# Édite .env et remplis ta clé API
```

### Avec pip

```bash
git clone https://github.com/Boughalmi-Nour/telecom-ai-agent.git
cd telecom-ai-agent
pip install -r requirements.txt
cp .env.example .env
```

---

## Configuration

Crée un fichier `.env` à la racine :

```env
# Groq (gratuit) — recommandé pour débuter
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxx


Obtenir une clé Groq gratuite → [console.groq.com](https://console.groq.com)

---

## Lancement

```bash
conda activate telecom-agent
streamlit run main.py
```

L'interface s'ouvre automatiquement sur `http://localhost:8501`

---

## Ajouter des documents à la base de connaissances

Dépose tes fichiers dans `data/docs/` :

```
data/docs/
├── spec_5g_nr.pdf
├── procedures_incidents.txt
└── architecture_core_network.md
```

Formats supportés : `.pdf`, `.txt`, `.md`

Puis clique sur **"Réindexer les documents"** dans la sidebar de l'interface.

---

## Exemples d'utilisation

| Question | Outil activé |
|---|---|
| "Analyse les KPIs de la région Nord" | `analyze_network` |
| "Diagnostique le ticket INC-4521" | `diagnose_incident` |
| "Prédit le churn des clients Premium" | `predict_churn` |
| "Génère la config du gNodeB site-42" | `generate_5g_config` |
| "Qu'est-ce que le handover en 5G NR ?" | `search_knowledge_base` (RAG) |

---

## Faire une démo

### Option 1 — Démo locale (la plus simple)

Lance l'app en local et partage ton écran.

```bash
streamlit run main.py
```


---

## Évolutions possibles

- Connecter les outils à de vraies APIs OSS/BSS
- Ajouter l'authentification utilisateur
- Intégrer un tableau de bord KPIs en temps réel
- Fine-tuner un modèle sur des données télécom propriétaires
- Ajouter la mémoire long-terme avec une base de données

---

## Auteur

Réalisé par **[Boughalmi Nour]** — Stage IA Générative Télécom — 2025

---

