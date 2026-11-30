"""Vector store operations."""

import faiss
import numpy as np


# Function 1: Create a FAISS index
def create_vector_store(embeddings):

    # Get the number of dimensions
    dimension = embeddings.shape[1]

    # Create an index using inner product similarity
    index = faiss.IndexFlatIP(dimension)

    # Add document embeddings to the index
    index.add(np.asarray(embeddings, dtype="float32"))

    return index


# Function 2: Search for similar document chunks
def search_similar_chunks(query_embedding, index, chunks, top_k=3):

    # Search for the top matching vectors
    scores, indices = index.search(
        np.asarray(query_embedding, dtype="float32"),
        min(top_k, len(chunks))
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx != -1:
            results.append({
                "text": chunks[idx]["text"],
                "page": chunks[idx]["page"],
                "score": float(score)
            })

    return results
