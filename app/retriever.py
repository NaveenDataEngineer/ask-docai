from app.embeddings import load_vector_store


# search chromadb for the most relevant chunks
def retrieve_docs(query, k=4):
    db = load_vector_store()
    results = db.similarity_search(query, k=k)
    return results


# join chunks into one block of text for the AI
def get_context(query):
    docs = retrieve_docs(query)
    context = "\n\n".join([doc.page_content for doc in docs])
    return context