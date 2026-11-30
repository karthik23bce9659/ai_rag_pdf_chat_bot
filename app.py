"""Application entry point."""

import streamlit as st

from rag_pipeline import prepare_document, answer_question


# Page configuration
st.set_page_config(
    page_title="PDF Question Answering System",
    page_icon="📚",
    layout="centered"
)

# Application title
st.title("📚 Chat with Your PDF")
st.write("Upload a PDF and ask questions about its content.")


# Store document data during the session
if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "index" not in st.session_state:
    st.session_state.index = None


# PDF upload section
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


# Process document
if st.button("Process PDF"):

    if uploaded_file is not None:

        with st.spinner("Processing your document..."):

            chunks, index = prepare_document(uploaded_file)

            st.session_state.chunks = chunks
            st.session_state.index = index

        st.success("PDF processed successfully!")

    else:
        st.warning("Please upload a PDF first.")


# Question answering section
if st.session_state.chunks is not None:

    st.subheader("Ask a question")

    question = st.text_input(
        "Enter your question about the PDF:"
    )

if st.button("Get Answer"):
    if question.strip():
        try:
            with st.spinner("Generating answer... Please wait."):
                answer, sources = answer_question(
                    question,
                    st.session_state.chunks,
                    st.session_state.index
                )

            st.subheader("AI Generated Answer")
            st.write(answer)

            st.subheader("Source Information")
            for source in sources:
                st.write("Page:", source["page"])
                st.write("Similarity:", round(source["score"], 3))
                st.write("Retrieved text:")
                st.write(source["text"])
                st.divider()

        except Exception as error:
            st.error("Unable to generate an answer. Please try again.")
            st.write("Error details:", str(error))
    else:
        st.warning("Please enter a question.")