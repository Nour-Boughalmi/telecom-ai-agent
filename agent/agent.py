from groq import Groq
from dotenv import load_dotenv
from agent.tools import TOOLS, execute_tool
import os, json
import re

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """Tu es un assistant agent IA spécialisé en télécommunications.

Tes domaines d'expertise :
- Réseaux mobiles 4G LTE et 5G NR (RAN, Core, Transport)
- Systèmes OSS/BSS et gestion des opérations réseau
- Analyse de KPIs et détection d'anomalies
- Diagnostic d'incidents et root cause analysis
- Prévention du churn et fidélisation client
- Standards 3GPP, architecture réseau opérateur

Instructions :
- Utilise toujours tes outils pour répondre aux questions techniques.
- Présente les résultats de manière structurée et professionnelle.
- Si une question dépasse tes outils, réponds avec ta connaissance des télécoms.
- Réponds en anglais, de façon claire et orientée solution.
"""


def format_json_result(data: dict) -> str:
    """Formate les résultats JSON en Markdown attrayant avec couleurs pro."""
    
    html_output = """<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 12px; padding: 20px; color: white; font-family: 'Segoe UI', sans-serif;">"""
    
    for key, value in data.items():
        if isinstance(value, list):
            html_output += f"""<div style="margin: 12px 0; padding: 10px; background: rgba(255,255,255,0.1); 
                            border-left: 4px solid #ffd700; border-radius: 4px;">
                            <strong style="color: #ffd700;">{key.replace('_', ' ').title()}:</strong><br>"""
            for item in value:
                html_output += f"<div style='margin-left: 10px; margin-top: 5px;'>• {item}</div>"
            html_output += "</div>"
        else:
            color = "#00ff88" if "%" in str(value) else "#ffffff"
            html_output += f"""<div style="margin: 12px 0; padding: 10px; background: rgba(255,255,255,0.1); 
                            border-left: 4px solid {color}; border-radius: 4px;">
                            <strong style="color: {color};">{key.replace('_', ' ').title()}:</strong> {value}
                            </div>"""
    
    html_output += "</div>"
    return html_output


def run_agent(user_message: str, history: list, rag_pipeline=None) -> tuple[str, list]:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += history
    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=2048
    )

    text = response.choices[0].message.content
    history = history + [
        {"role": "user", "content": user_message},
        {"role": "assistant", "content": text}
    ]
    return text, history