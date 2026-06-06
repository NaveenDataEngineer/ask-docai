# Ask DocAI
Chat with your documents using AI. Upload a PDF or DOCX file and ask questions in plain English.
## What it does
Upload any document and ask questions about it. The app reads the document, stores it in a vector database, and uses an LLM to answer questions based on the content.
## Tech Stack
- Python - Core language
- LangChain - RAG pipeline and document processing
- ChromaDB - Vector database for similarity search
- HuggingFace Embeddings - sentence-transformers/all-MiniLM-L6-v2
- Groq LLM - Fast LLM inference for answer generation
- Streamlit - Frontend UI
## How it works

User uploads a PDF or DOCX file
Document is split into chunks of 500 characters
Each chunk is converted into a vector using HuggingFace embeddings
Vectors are stored in ChromaDB locally
User types a question
Question is converted to a vector and matched against stored chunks
Top 4 matching chunks are sent to Groq LLM with the question
LLM reads the context and returns a precise answer

## Project Structure
ask-docai/
app/
ingest.py - loads and chunks PDF/DOCX files
embeddings.py - converts chunks to vectors, stores in ChromaDB
retriever.py - searches ChromaDB for relevant chunks
chain.py - sends question + context to Groq LLM
frontend/
streamlit_app.py - Streamlit UI
data/ - uploaded documents stored here
.env - API keys not included in repo
requirements.txt
README.md
## Setup
git clone https://github.com/NaveenDataEngineer/ask-docai.git
cd ask-docai
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
Create a .env file in the root folder with your Groq API key:
GROQ_API_KEY=your_groq_api_key_here
Get a free Groq API key at console.groq.com
## Run
streamlit run frontend/streamlit_app.py
Open http://localhost:8501 in your browser.
## Use Cases
- Upload company policy docs and ask HR questions
- Upload a contract and find specific clauses instantly
- Upload research papers and get quick answers
- Upload manuals and ask how to complete specific tasks
## What I learned
- Building end to end RAG pipelines using LangChain
- Vector similarity search with ChromaDB and HuggingFace embeddings
- Integrating Groq LLM API for fast inference
- Building interactive AI apps with Streamlit