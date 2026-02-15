from pydantic import BaseModel
from fastapi import FastAPI
from ai import get_ai_response

app = FastAPI()

class ChatRequest(BaseModel):
        message: str
    
@app.get("/")
def home():
    return {"Hello": "World"}
        
@app.post("/chat")
def chat(req: ChatRequest):
    reply = get_ai_response(req.message)
    return {"reply":reply}

