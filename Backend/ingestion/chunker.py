
def chunk_pdf(pages: list, chunk_size: int = 500, overlap: int = 50, source: str = "pdf") -> list:
    full_text = " ".join([p["Text"] for p in pages])

    words = full_text.split()
    chunks = []

    i = 0
    while i < len(words):
        chunk_words = words[i:i + chunk_size]
        chunk_text = " ".join(chunk_words)
        chunks.append({"chunk_index": len(chunks), "text": chunk_text, "source": source})
        i += chunk_size - overlap
    return chunks

