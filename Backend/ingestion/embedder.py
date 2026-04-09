import os
import chromadb
from google import genai
from dotenv import load_dotenv

load_dotenv()
client_genai= genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(name="scholarmind_collection")

def embed_chunks(chunks: list) -> None:
    for chunk in chunks:
        result = client_genai.models.embed_content(
            model="gemini-embedding-001",
            contents=chunk["text"]
        )
        embedding_vector = result.embeddings[0].values

        collection.add(
            documents=[chunk["text"]],
            embeddings=[embedding_vector],
            ids=[f"chunk_{chunk['chunk_index']}"],
            metadatas=[{"source" : chunk["source"]}]
        )


def search_chunks(query: str, n_results: int = 3, source: str = None) -> list:
    result = client_genai.models.embed_content(
        model="gemini-embedding-001",
        contents=query
    )
    query_embedding = result.embeddings[0].values
    
    # filter by source kalau ada
    where = {"source": source} if source else None
    
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where=where  # ← tambah ini
    )
    return results["documents"][0]
