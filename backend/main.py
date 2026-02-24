#Setup Pydantic Model
from pydantic import BaseModel
from typing import List, Any

class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[Any]
    allow_search: bool
    session_id: str

#Step1 Setup AI Agent from Frontend Request
from fastapi import FastAPI
from ai_agent import get_response_from_ai_agent
ALLOWED_MODELS = {
    "groq": ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"]
}

app = FastAPI(title="AI Agent")

@app.post("/chat")
def chat_endpoint(request: RequestState):

    if request.model_name not in ALLOWED_MODELS[request.model_provider]:
        return {"error": "Invalid model name. Kindly select a valid AI Model"}

    query = request.messages
    allow_search = request.allow_search
    system_prompt = request.system_prompt
    session_id = request.session_id

    response=get_response_from_ai_agent(query, allow_search, system_prompt, session_id)

    return {"response": response}

# Run app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=9999)
