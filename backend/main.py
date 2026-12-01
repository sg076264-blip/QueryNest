
import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from groq import Groq

# Load environment variables from backend/.env
load_dotenv()

app = FastAPI(
    title="QueryNest API",
    description="AI-powered Customer Support Platform",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Welcome to QueryNest!",
        "status": "API is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "QueryNest"
    }


@app.post("/ask")
def ask_ai(request: ChatRequest):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Groq API key is not configured."
        )

    client = Groq(api_key=api_key)

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are QueryNest, a helpful AI assistant. "
                        "Answer questions clearly and accurately. "
                        "Do not claim to know business-specific "
                        "information unless it is provided."
                    )
                },
                {
                    "role": "user",
                    "content": request.question
                }
            ],
            max_completion_tokens=500
        )

        return {
            "question": request.question,
            "answer": response.choices[0].message.content,
            "model": response.model
        }

    except Exception as e:
        print("GROQ ERROR:", repr(e))

        raise HTTPException(
            status_code=502,
            detail="Unable to get a response from the AI service."
        )