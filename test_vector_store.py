
from embeddings import generate_embeddings, generate_query_embedding
from vector_store import create_vector_store, search_similar_chunks

# Sample document chunks
chunks = [
    {"text": "Artificial intelligence enables machines to perform tasks that normally require human intelligence.", "page": 1},
    {"text": "Machine learning is a subset of artificial intelligence.", "page": 2},
    {"text": "Python is a popular programming language.", "page": 3}
]

# Convert document text into embeddings
texts = [chunk["text"] for chunk in chunks]
embeddings = generate_embeddings(texts)

# Create FAISS vector database
index = create_vector_store(embeddings)

# Convert user question into an embedding
question = "What is artificial intelligence?"
query_embedding = generate_query_embedding(question)

# Search for the most relevant chunks
results = search_similar_chunks(query_embedding, index, chunks, top_k=1)

# Display results
for result in results:
    print("\nPage:", result["page"])
    print("Similarity:", result["score"])
    print("Text:", result["text"])
