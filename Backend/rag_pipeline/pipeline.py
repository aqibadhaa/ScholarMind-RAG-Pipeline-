from Backend.ingestion.embedder import search_chunks
from groq import Groq
import os
from dotenv import load_dotenv


load_dotenv()
client_groq = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask(query:str, source:str = None) -> str:
    relevant_chunks = search_chunks(query, n_results=5, source=source)

    context = "\n\n".join(relevant_chunks)

    prompt = f"""Anda merupakan sebuah asisten akademik yang bisa membantu konten kreator.
    Jawab pertanyaan berikut berdasarkan konteks yang diberikan.
    Jika jawaban tidak ada di konteks, katakan tidak tahu.
    Konteks : {context}
    Pertanyaan : {query}
    Jawaban :"""

    response = client_groq.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content