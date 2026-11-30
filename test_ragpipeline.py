
from rag_pipeline import prepare_document, answer_question

# Load and process PDF
pdf_path = "sample.pdf"

chunks, index = prepare_document(pdf_path)

print("PDF processed successfully!")

# Ask a question
question = input("\nAsk a question about your PDF: ")

# Generate answer
answer, sources = answer_question(
    question,
    chunks,
    index
)

print("\n===== AI GENERATED ANSWER =====")
print(answer)

print("\n===== SOURCE INFORMATION =====")

for source in sources:
    print("Page:", source["page"])
    print("Similarity:", source["score"])
    print("Text:", source["text"])
    print("------------------------")
