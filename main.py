import os
from typing import Literal
from fastapi import FastAPI
from openai import AsyncOpenAI
from pydantic import BaseModel, Field

app = FastAPI(title="AI Customer Support Triage API")

client = AsyncOpenAI(
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1"),
    api_key="ollama",
)

class TicketRequest(BaseModel):
    message: str = Field(..., min_length=5, description="Raw customer support message")

class TicketAnalysis(BaseModel):
    category: Literal["Billing", "Technical Bug", "Account Access", "Feature Request", "General"]
    urgency: Literal["Low", "Medium", "High", "Critical"]
    sentiment_score: int = Field(..., ge=1, le=5, description="1 = Very Angry, 5 = Happy")
    summary: str
    suggested_reply: str
    requires_human_escalation: bool

@app.post("/analyze", response_model=TicketAnalysis)
async def analyze_ticket(request: TicketRequest):
    completion = await client.beta.chat.completions.parse(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": "You are a senior customer support triage AI. Classify the ticket accurately and write a polite, concise reply.",
            },
            {"role": "user", "content": request.message},
        ],
        response_format=TicketAnalysis,
    )
    return completion.choices[0].message.parsed
@app.get("/health")
async def health_check():
       return {"status":"running","model": "llama3.2.3b"}
    
