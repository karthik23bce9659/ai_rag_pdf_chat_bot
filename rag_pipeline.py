
from document_processor import extract_text_from_pdf, split_text_into_chunks
from embeddings import generate_embeddings, generate_query_embedding
from vector_store import create_vector_store, search_similar_chunks
from gemini_service import generate_answer

# Function 1: Process the PDF and prepare the vector database
def prepare_document(pdf_file):

    # Extract text from PDF
    pages = extract_text_from_pdf(pdf_file)

    # Split extracted text into chunks
    chunks = split_text_into_chunks(pages)

    if not chunks:
        raise ValueError("No readable text found in the PDF.")

    # Generate embeddings for all chunks
    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)

    # Create FAISS vector index
    index = create_vector_store(embeddings)

    return chunks, index


# Function 2: Retrieve relevant context for a question
def retrieve_context(question, chunks, index, top_k=2):

    # Convert question into an embedding
    query_embedding = generate_query_embedding(question)

    # Search for relevant chunks
    results = search_similar_chunks(
        query_embedding,
        index,
        chunks,
        top_k
    )

    return results



# Function 3: Generate an answer using retrieved context
def answer_question(question, chunks, index):

    # Retrieve relevant document chunks
    results = retrieve_context(question, chunks, index)

    # Combine retrieved text into one context
    context = "\n\n".join(
        result["text"] for result in results
    )

    # Generate answer using Gemini
    answer = generate_answer(question, context)

    return answer, results
