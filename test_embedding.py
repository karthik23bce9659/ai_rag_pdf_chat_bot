
from embeddings import generate_embeddings, generate_query_embedding

# Sample document sentences
texts = [
    "I love learning artificial intelligence.",
    "I enjoy studying AI.",
    "The weather is very hot today."
]

# Generate embeddings for documents
embeddings = generate_embeddings(texts)

print("Document embedding shape:", embeddings.shape)

# Generate embedding for a user question
question = "What is AI?"
query_embedding = generate_query_embedding(question)

print("Question embedding shape:", query_embedding.shape)
