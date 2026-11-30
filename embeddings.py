
from sentence_transformers import SentenceTransformer
import numpy as np


# Step 1: Load the pretrained embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


# Step 2: Generate embeddings for document chunks
def generate_embeddings(texts):

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return np.asarray(embeddings, dtype="float32")


# Step 3: Generate embedding for user question
def generate_query_embedding(query):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return np.asarray(query_embedding, dtype="float32")
