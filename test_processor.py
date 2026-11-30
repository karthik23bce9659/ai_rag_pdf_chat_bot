
from document_processor import (
    extract_text_from_pdf,
    split_text_into_chunks
)

pages = extract_text_from_pdf("sample.pdf")

print("Pages extracted:", len(pages))

chunks = split_text_into_chunks(pages)

print("Chunks created:", len(chunks))

if chunks:
    print("\nFirst chunk:")
    print(chunks[0]["text"])

    print("\nPage number:")
    print(chunks[1]["page"])
