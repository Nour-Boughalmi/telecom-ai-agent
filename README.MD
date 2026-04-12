# Telecom AI Agent

**Telecom AI Agent** | Python, Llama 3.3 70B, Groq, ChromaDB, Streamlit — *2025*

- Built an AI agent using a **ReAct agentic loop** with **native tool calling** for telecom operations
- Integrated a **RAG pipeline** (ChromaDB + SentenceTransformers) for semantic search over 3GPP specs and runbooks
- Features: **network KPI analysis**, **incident root cause diagnosis**, **churn prediction**, and **5G gNodeB config generation**

---



> The agent understands natural language queries, automatically selects the right tool, and responds like a network expert.

---

## Features

- **Network KPI Analysis** — availability, latency, throughput, and alerts per region
- **Incident Diagnosis** — root cause analysis and corrective actions
- **Churn Prediction** — customer segmentation and retention offers
- **5G Config Generation** — automated gNodeB node configuration
- **RAG Knowledge Base** — semantic search over telecom documents (3GPP, runbooks, procedures)

---

## Architecture

```
user
  ↓
app.py            ← web chat interface
  ↓
agent/agent.py    ← ReAct loop: LLM + tool decision
  ↓                      ↓
Groq API          agent/tools.py    ← telecom business tools
                         ↓
                  rag/pipeline.py   ← ChromaDB RAG
                         ↓
                  data/docs/        ← your PDFs / TXTs
```

### Request flow

```
"Diagnose ticket INC-4521"
  → Agent sends message to LLM with tool list
  → LLM decides: diagnose_incident(ticket_id="INC-4521")
  → Python executes the function → returns root cause + actions
  → LLM formats the final response in natural language
```

### Tech Stack

| Component  | Technology                        |
|------------|-----------------------------------|
| Interface  | Streamlit / Flask                 |
| LLM        | Llama 3.3 70B via Groq            |
| Agent loop | ReAct pattern (native tool calling)|
| RAG        | ChromaDB + SentenceTransformers   |
| Embeddings | all-MiniLM-L6-v2                  |
| Language   | Python 3.11                       |

---

## Project Structure

```
telecom-agent/
├── agent/
│   ├── agent.py         # Agent loop + system prompt
│   └── tools.py         # Telecom tools + JSON definitions
├── rag/
│   └── pipeline.py      # Doc ingestion + semantic search
├── data/
│   └── docs/            # Drop your telecom PDFs/TXTs here
├── app.py
├── templates/
│   └── index.html
├── .env.example
└── requirements.txt
```

---

## Installation

**Prerequisites:** Python 3.11, a free [Groq](https://console.groq.com) API key.

```bash
git clone https://github.com/Nour-Boughalmi/telecom-ai-agent.git
cd telecom-ai-agent
pip install -r requirements.txt
cp .env.example .env   # then fill in your API key
```

---

## Configuration

Create a `.env` file at the root:

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxx
```

---

## Run

```bash
streamlit run app.py
```

App available at `http://localhost:8501`

---

## Usage Examples

| Query | Tool triggered |
|-------|---------------|
| "Analyze KPIs for the North region" | `analyze_network` |
| "Diagnose ticket INC-4521" | `diagnose_incident` |
| "Predict churn for Premium customers" | `predict_churn` |
| "Generate config for gNodeB site-42" | `generate_5g_config` |
| "What is handover in 5G NR?" | `search_knowledge_base` (RAG) |

---

## Adding Documents to the Knowledge Base

Drop your files into `data/docs/`:

```
data/docs/
├── spec_5g_nr.pdf
├── incident_procedures.txt
└── core_network_architecture.md
```

Supported formats: `.pdf`, `.txt`, `.md`

Then click **"Re-index documents"** in the sidebar.

---

## Author

Built by **Boughalmi Nour** — Generative AI Internship, Telecom — 2025
