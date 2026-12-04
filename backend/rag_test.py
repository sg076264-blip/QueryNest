
import os
import chromadb
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Connect to Groq
api_key = os.getenv("GROQ_API_KEY")
groq_client = Groq(api_key=api_key)

# Connect to ChromaDB
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(
    name="querynest_faqs"
)

# Customer question
question = "How can I get my money back?"

# Retrieve relevant FAQs
results = collection.query(
    query_texts=[question],
    n_results=2
)

# Provisional distance threshold
DISTANCE_THRESHOLD = 1.5

# Filter relevant FAQs
relevant_faqs = []

for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    if distance <= DISTANCE_THRESHOLD:
        relevant_faqs.append(document)

print("Relevant FAQs:", relevant_faqs)
print("Similarity Distances:", results["distances"][0])

# Check whether relevant information exists
if not relevant_faqs:
    print("\nQueryNest Answer:")
    print(
        "Sorry, I don't have this information. "
        "Please contact human support."
    )

else:
    context = "\n".join(relevant_faqs)

    # Ask Groq using retrieved context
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

    print("\nQueryNest Answer:")
    print(response.choices[0].message.content)
