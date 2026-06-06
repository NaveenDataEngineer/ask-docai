import os
from groq import Groq
from dotenv import load_dotenv
from app.retriever import get_context

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# send question + context to groq and get answer
def ask_question(question):
    context = get_context(question)

    prompt = f"""Use the context below to answer the question.

Context:
{context}

Question: {question}

Answer:"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content