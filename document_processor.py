
from pypdf import PdfReader


# Extract text from PDF
def extract_text_from_pdf(pdf_file):

    reader = PdfReader(pdf_file)

    pages_text = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():

            pages_text.append({
                "page": page_number,
                "text": text
            })

    return pages_text


# Split extracted text into chunks
def split_text_into_chunks(pages_text, chunk_size=800, chunk_overlap=150):

    if chunk_size <= 0 or chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    chunks = []

    for page in pages_text:

        text = page["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            if chunk_text.strip():

                chunks.append({
                    "text": chunk_text,
                    "page": page["page"]
                })

            start += chunk_size - chunk_overlap

    return chunks
