import streamlit as st
from agent.agent import run_agent
from rag.pipeline import RAGPipeline

# ━━━ PAGE CONFIGURATION ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

st.set_page_config(
    page_title="Telecom AI Assistant",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom styling pour un look moderne
st.markdown("""
    <style>
    .main { background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); }
    .stChatMessage { background-color: white; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
    h1, h2, h3 { color: #2c3e50; font-weight: 700; }
    .stButton>button { border-radius: 8px; border: none; font-weight: 600; transition: all 0.3s; }
    .stButton>button:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0,0,0,0.15); }
    </style>
    """, unsafe_allow_html=True)

# ━━━ INITIALIZATION ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

@st.cache_resource
def load_rag():
    rag = RAGPipeline()
    if rag.doc_count == 0:
        rag.ingest()
    return rag

rag = load_rag()

if "history" not in st.session_state:
    st.session_state.history = []
if "display" not in st.session_state:
    st.session_state.display = []

# ━━━ SIDEBAR QUICK ACTIONS ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

with st.sidebar:
    st.markdown("### Quick Actions")
    
    examples = {
        "📊 Network KPIs": "Analyze network KPIs for region North",
        "🚨 Incident Support": "Diagnose incident INC-4521",
        "⚠️ Churn Prediction": "Predict churn risk for Premium customers",
        "⚙️ 5G Config": "Generate 5G configuration for site gNodeB-42",
        "📚 5G Standards": "What is handover in 5G NR?",
    }
    
    for label, prompt in examples.items():
        if st.button(label, use_container_width=True, key=label):
            st.session_state.pending = prompt
    
    st.divider()
    if st.button("🔄 Reset Conversation", use_container_width=True):
        st.session_state.history = []
        st.session_state.display = []
        st.rerun()

# ━━━ HEADER ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 style="margin: 0;">🌐 Telecom AI Assistant</h1>
        <p style="color: #666; font-size: 16px; margin-top: 10px;">
            <strong>Network Intelligence · Incident Resolution · Churn Analytics · 5G Configuration</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ━━━ CHAT INTERFACE ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

chat_container = st.container()
with chat_container:
    for msg in st.session_state.display:
        with st.chat_message(msg["role"], avatar="👤" if msg["role"] == "user" else "🤖"):
            st.markdown(msg["content"], unsafe_allow_html=True)

# ━━━ USER INPUT ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

prompt = st.chat_input(
    placeholder="Ask your question... (Network analysis, incidents, churn prediction, 5G config)"
)

# Handle pending prompt from sidebar
if "pending" in st.session_state:
    prompt = st.session_state.pop("pending")

if prompt:
    # Display user message
    st.session_state.display.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)
    
    # Get and display response
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Processing..."):
            response, new_history = run_agent(
                prompt, st.session_state.history, rag_pipeline=rag
            )
        st.markdown(response, unsafe_allow_html=True)
    
    # Update session state
    st.session_state.history = new_history
    st.session_state.display.append({"role": "assistant", "content": response})