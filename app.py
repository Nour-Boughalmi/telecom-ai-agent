from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from agent.agent import run_agent
from rag.pipeline import RAGPipeline
from jinja2 import Environment, FileSystemLoader, select_autoescape
import os
import json

app = FastAPI(
    title="Telecom AI Assistant",
    description="AI-powered telecom assistant with web interface"
)

# Add session middleware
app.add_middleware(SessionMiddleware, secret_key="telecom-ai-secret-key-2024")

# Templates — use absolute path to avoid resolution issues
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
jinja_env = Environment(
    loader=FileSystemLoader(TEMPLATES_DIR),
    autoescape=select_autoescape(["html", "xml"]),
    cache_size=0
)

# Initialize RAG
rag = RAGPipeline()
if rag.doc_count == 0:
    rag.ingest()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    # Get messages from session
    messages = request.session.get('messages', [])
    template = jinja_env.get_template("index.html")
    html_content = template.render(messages=messages)
    return HTMLResponse(content=html_content)

@app.post("/query", response_class=HTMLResponse)
async def query_agent(request: Request, user_query: str = Form(...)):
    # Get current messages from session
    messages = request.session.get('messages', [])
    
    # Add user message
    messages.append({"role": "user", "content": user_query})
    
    # Get response from agent
    response, _ = run_agent(user_query, [], rag)
    
    # Add bot response
    messages.append({"role": "bot", "content": response})
    
    # Update session
    request.session['messages'] = messages
    
    template = jinja_env.get_template("index.html")
    html_content = template.render(messages=messages)
    return HTMLResponse(content=html_content)

@app.post("/clear")
async def clear_chat(request: Request):
    request.session.pop('messages', None)
    return RedirectResponse(url="/", status_code=303)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)