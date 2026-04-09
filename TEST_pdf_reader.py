
from Backend.ingestion.pdf_reader import extract_text_by_page

result = extract_text_by_page("Uploads/Perbandingan Algoritma Machine Learning dan Deep Learning Dalam Analisis Sentimen Komentar Video YouTube Berjudul Hidup Tanpa Sosial Media.pdf")

for item in result:
    print(f"Page {item['Page']}:")
    print(item['Text'][:200])  # print 200 karakter pertama aja
    print("---")

from Backend.ingestion.chunker import chunk_pdf

chunks = chunk_pdf(result, source="Uploads/Perbandingan Algoritma Machine Learning dan Deep Learning Dalam Analisis Sentimen Komentar Video YouTube Berjudul Hidup Tanpa Sosial Media.pdf")

print(f"Total chunks: {len(chunks)}")
print(chunks[0])
print("---")
print(chunks[1])

from Backend.ingestion.embedder import embed_chunks, search_chunks

embed_chunks(chunks)
print("Proes Embedding selesai.")

hasil_search = search_chunks("Metode apa yang digunakan dalam penelitian ini?")
print("\n Hasil pencarian:")
for doc in hasil_search:
    print(doc[:400])
    
from Backend.rag_pipeline.pipeline import ask

jawaban = ask("Apa kesimpulan dari penelitian ini?")
print("Jawaban : ",jawaban)