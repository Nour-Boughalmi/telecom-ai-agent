import json

# ━━━ VISUALISATION UTILITIES ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def format_metric_markdown(title: str, data: dict, colors: list = None) -> str:
    """Formate les métriques en Markdown attrayant avec couleurs pro."""
    if not colors:
        colors = ["#667eea", "#764ba2", "#f093fb", "#4facfe"]
    
    md = f"## 📊 {title}\n\n"
    md += '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px;">\n'
    
    for i, (key, value) in enumerate(data.items()):
        color = colors[i % len(colors)]
        md += f'''<div style="background: {color}; color: white; padding: 15px; border-radius: 8px; text-align: center;">
            <div style="font-weight: bold; font-size: 14px; opacity: 0.9;">{key.replace('_', ' ').title()}</div>
            <div style="font-size: 20px; font-weight: bold; margin-top: 8px;">{value}</div>
        </div>\n'''
    
    md += '</div>\n'
    return md

TOOLS = [
    {
        "name": "analyze_network",
        "description": "Analyse les KPIs réseau (latence, débit, disponibilité, alertes) pour une région télécom.",
        "input_schema": {
            "type": "object",
            "properties": {
                "region": {"type": "string", "description": "Nom de la région (ex: Nord, Sud, Centre)"}
            },
            "required": ["region"]
        }
    },
    {
        "name": "diagnose_incident",
        "description": "Diagnostique un incident réseau à partir d'un ticket ID. Retourne la root cause et les actions correctives.",
        "input_schema": {
            "type": "object",
            "properties": {
                "ticket_id": {"type": "string", "description": "Identifiant du ticket (ex: INC-4521)"}
            },
            "required": ["ticket_id"]
        }
    },
    {
        "name": "predict_churn",
        "description": "Prédit le risque de churn pour un segment client et recommande des offres de rétention.",
        "input_schema": {
            "type": "object",
            "properties": {
                "segment": {"type": "string", "description": "Segment client (ex: Premium, B2B, Grand public)"}
            },
            "required": ["segment"]
        }
    },
    {
        "name": "generate_5g_config",
        "description": "Génère automatiquement une configuration réseau 5G pour un nœud radio (gNodeB).",
        "input_schema": {
            "type": "object",
            "properties": {
                "site_id": {"type": "string", "description": "Identifiant du site (ex: site-42)"},
                "band": {"type": "string", "description": "Bande de fréquence (ex: n78, n41)", "default": "n78"},
                "bandwidth_mhz": {"type": "integer", "description": "Largeur de bande en MHz", "default": 100}
            },
            "required": ["site_id"]
        }
    },
    {
        "name": "search_knowledge_base",
        "description": "Recherche dans la base de connaissances télécom (docs 3GPP, procédures, runbooks).",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "La question ou le sujet à rechercher"}
            },
            "required": ["query"]
        }
    }
]


def execute_tool(name: str, inputs: dict, rag_pipeline=None) -> str:
    """Exécute l'outil demandé et retourne le résultat formaté."""

    if name == "analyze_network":
        data = {
            "Availability": "99.7%",
            "Latency": "12.3 ms",
            "Throughput": "45.2 Gbps",
            "Active Alerts": "3",
            "Critical": "1"
        }
        md = format_metric_markdown(f"Network Analysis - {inputs['region']}", data, 
                                   ["#667eea", "#764ba2", "#f093fb", "#4facfe", "#ff6b6b"])
        md += "\n**Recommended Actions:**\n"
        md += "- • Monitor CPU utilization on RAN nodes\n"
        md += "- • Optimize load balancing configuration\n"
        md += "- • Schedule preventive maintenance\n"
        return md

    elif name == "diagnose_incident":
        md = f"## 🚨 Incident Report: {inputs['ticket_id']}\n\n"
        md += '<div style="background: #fff3cd; border-left: 4px solid #ff9800; padding: 15px; border-radius: 8px; margin: 10px 0;">\n'
        md += '<strong style="color: #ff9800;">Root Cause:</strong> Bandwidth saturation on node NE-4521\n'
        md += '</div>\n\n'
        
        md += '### Affected Services\n'
        md += '<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px;">\n'
        for service in ["VoLTE", "5G NR Data"]:
            md += f'<div style="background: #ffebee; padding: 10px; border-radius: 8px; border-left: 4px solid #f44336;">📱 {service}</div>\n'
        md += '</div>\n\n'
        
        md += '### 🔧 Corrective Actions\n'
        md += '1. Reallocate capacity to node NE-4522\n'
        md += '2. Enable automatic load balancing\n'
        md += '3. Escalate if not resolved within 30 min\n\n'
        md += '<div style="background: #e8f5e9; padding: 10px; border-radius: 8px;">💡 <strong>Confidence: 87%</strong></div>\n'
        return md

    elif name == "predict_churn":
        data = {
            "Churn Risk": "23%",
            "At-Risk Customers": "1,450",
            "Confidence": "88%"
        }
        md = format_metric_markdown(f"Churn Prediction - {inputs['segment']}", data,
                                   ["#ef5350", "#ec407a", "#ab47bc"])
        md += "### Risk Factors\n"
        md += "- **Price Sensitivity** (45%)\n"
        md += "- **Network Quality** (35%)\n"
        md += "- **Customer Support** (20%)\n\n"
        md += "### Retention Offers\n"
        md += "- 🎁 5G Premium Bundle (+6 months free)\n"
        md += "- 💰 Loyalty Plan (10% discount)\n"
        md += "- ⭐ VIP Support upgrade\n"
        return md

    elif name == "generate_5g_config":
        md = f"""## ⚙️ 5G gNodeB Configuration

### {inputs['site_id']}

```ini
[Radio Setup]
frequency_band    : {inputs.get('band', 'n78')}
bandwidth_mhz     : {inputs.get('bandwidth_mhz', 100)}
mimo_layers       : 4
tx_power_dbm      : 46
duplex_mode       : TDD

[Core Connectivity]
amf_address       : 10.0.0.1
upf_address       : 10.0.0.2
n2_interface      : enabled
n3_interface      : enabled
sctp_port         : 38412

[QoS Configuration]
slice_type        : eMBB
five_qi_default   : 9
```

✅ Configuration ready for deployment
"""
        return md

    elif name == "search_knowledge_base":
        if rag_pipeline:
            return rag_pipeline.query(inputs["query"])
        return "📚 Knowledge base not loaded. Upload documents to data/docs/ folder."

    return f"❌ Tool '{name}' not found."