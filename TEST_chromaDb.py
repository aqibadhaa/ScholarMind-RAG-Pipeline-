from Backend.ingestion.embedder import collection

result = collection.get()
print(result["metadatas"])

collection.delete(where={"source": {"$ne": ""}})
print("ChromaDB cleared!")