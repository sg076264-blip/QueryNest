
import chromadb

# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create a collection
collection = client.get_or_create_collection(
    name="querynest_faqs"
)

print("ChromaDB connected successfully!")
print("Collection:", collection.name)


# Sample FAQs
faqs = [
    "Our refund policy allows returns within 7 days.",
    "Our customer support is available from 9 AM to 6 PM.",
    "Customers can contact support through email."
]

# Unique IDs for each FAQ
ids = ["faq1", "faq2", "faq3"]

# Store FAQs in ChromaDB
collection.upsert(
    ids=ids,
    documents=faqs
)

print("FAQs stored successfully!")

# Check total stored FAQs
print("Total FAQs:", collection.count())


# Customer's question
question = "How can I get my money back?"

# Search for relevant FAQs
results = collection.query(
    query_texts=[question],
    n_results=2
)

print("\nCustomer Question:", question)
print("\nRelevant FAQs:")

for faq in results["documents"][0]:
    print("-", faq)
