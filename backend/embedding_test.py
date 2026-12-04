
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Two sentences
sentences = [
    "What is your refund policy?",
    "How can I get my money back?",
    "What are your office working hours?"
]

# Generate embeddings
embeddings = model.encode(sentences)

# Compare their similarity
print("Question 1 vs Question 2:")
print(cosine_similarity(
    [embeddings[0]],
    [embeddings[1]]
)[0][0])

print("Question 1 vs Question 3:")
print(cosine_similarity(
    [embeddings[0]],
    [embeddings[2]]
)[0][0])

print("\nEmbedding Shape:", embeddings.shape)

print("\nFirst Sentence Vector:")
print(embeddings[0])

print("\nVector Dimensions:")
print(len(embeddings[0]))
