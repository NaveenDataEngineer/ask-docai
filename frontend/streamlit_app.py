import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ingest import load_document, chunk_documents
from app.embeddings import build_vector_store
from app.chain import ask_question

st.title("Ask DocAI")
st.write("Upload a document and ask questions about it")

# file upload section
uploaded_file = st.file_uploader("Upload your PDF or DOCX", type=["pdf", "docx"])

if uploaded_file:
    # save uploaded file to data folder
    file_path = os.path.join("data", uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(f"Uploaded: {uploaded_file.name}")

    # process the document
    with st.spinner("Reading document..."):
        docs = load_document(file_path)
        chunks = chunk_documents(docs)
        build_vector_store(chunks)

    st.success("Document ready! Ask your question below.")

    # question input
    question = st.text_input("Ask a question about your document")

    if question:
        with st.spinner("Thinking..."):
            answer = ask_question(question)
        st.write("### Answer")
        st.write(answer)