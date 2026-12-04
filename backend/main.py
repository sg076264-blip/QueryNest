
import os

import certifi
import chromadb
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from groq import Groq
from pymongo import MongoClient
from datetime import datetime, timezone
from bson import ObjectId

load_dotenv()

# MongoDB connection
MONGODB_URI = os.getenv("MONGODB_URI")

mongo_client = MongoClient(
    MONGODB_URI,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=5000
)


database = mongo_client["querynest_db"]

unanswered_collection = database["unanswered_questions"]

# FastAPI application
app = FastAPI(
    title="QueryNest API",
    description="AI-powered Customer Support Platform",
    version="1.0.0"
)

# ChromaDB connection
chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = chroma_client.get_or_create_collection(
    name="querynest_faqs"
)

# Configuration
DISTANCE_THRESHOLD = 1.5
MAX_RESULTS = 2


# Request model
class ChatRequest(BaseModel):
    question: str


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to QueryNest!",
        "status": "API is running successfully"
    }


# Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "QueryNest"
    }

@app.get("/db-health")
def database_health():

    try:
        mongo_client.admin.command("ping")

        return {
            "status": "connected",
            "database": "querynest_db",
            "collection": "unanswered_questions"
        }

    except Exception as e:
        print("MONGODB ERROR:", repr(e))

        raise HTTPException(
            status_code=503,
            detail="MongoDB connection failed."
        )
def log_unanswered_question(question: str):
    unanswered_collection.insert_one({
        "question": question,
        "status": "pending",
        "created_at": datetime.now(timezone.utc)
    }) 

@app.get("/unanswered-questions")
def get_unanswered_questions():
    questions = list(
        unanswered_collection.find(
            {},
            {"_id": 1}
        ).sort("created_at", -1)
    )
    return {"questions": questions}

@app.patch("/unanswered-questions/{question_id}")
def resolve_question(question_id: str):
    if not ObjectId.is_valid(question_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid question ID"
        )

    result = unanswered_collection.update_one(
        {"_id": ObjectId(question_id)},
        {"$set": {"status": "resolved"}}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Question not found"
        )

    return {
        "message": "Question marked as resolved",
        "question_id": question_id,
        "status": "resolved"
    }

# RAG-powered chat endpoint
@app.post("/ask")
def ask_ai(request: ChatRequest):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Groq API key is not configured."
        )

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        # Check whether FAQs exist
        total_faqs = collection.count()

        if total_faqs == 0:
            log_unanswered_question(question)
            return {
                "question": question,
                "answer": (
                    "Sorry, I don't have this information. "
                    "Please contact human support."
                ),
                "source": "fallback"
            }

        # Retrieve relevant FAQs
        results = collection.query(
            query_texts=[question],
            n_results=min(MAX_RESULTS, total_faqs)
        )

        # Filter FAQs using distance
        relevant_faqs = []

        for document, distance in zip(
            results["documents"][0],
            results["distances"][0]
        ):
            if distance <= DISTANCE_THRESHOLD:
                relevant_faqs.append(document)

        # No relevant information found
        if not relevant_faqs:
            log_unanswered_question(question)
            return {
                "question": question,
                "answer": (
                    "Sorry, I don't have this information. "
                    "Please contact human support."
                ),
                "source": "fallback"
            }

        # Prepare context
        context = "\n".join(relevant_faqs)

        # Connect to Groq
        groq_client = Groq(api_key=api_key)

        response = groq_client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are QueryNest, a customer support assistant. "
                        "Answer strictly using the provided context. "
                        "Do not add assumptions, conditions, dates, "
                        "deadlines, or policies that are not explicitly "
                        "mentioned in the context. "
                        "If the answer is not explicitly available, "
                        "say you don't have that information and "
                        "suggest contacting human support. "
                        "Never guess or invent details."
                    )
                },
                {
                    "role": "user",
                    "content": f"""
                    Context:
                    {context}

                    Customer Question:
                    {question}
                    """
                }
            ],
            max_completion_tokens=300
        )

        answer = response.choices[0].message.content

        return {
            "question": question,
            "answer": answer,
            "source": "knowledge_base",
            "relevant_faqs": relevant_faqs
        }

    except Exception as e:
        print("QUERYNEST ERROR:", repr(e))

        raise HTTPException(
            status_code=502,
            detail="Unable to process your question right now."
        )
