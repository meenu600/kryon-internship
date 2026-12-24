import chromadb
from day14_common import text, chunk_text, embed

db = chromadb.EphemeralClient()

tests = [
    ("How much does it cost to cancel a ticket?", "100 dollars"),
    ("Can my small dog fly in the cabin and what does it cost?", "60 dollars"),
    ("What is the fee if my bag is too heavy?", "40 dollars"),
]

for size, overlap in [(100, 20), (200, 50), (300, 50)]:
    chunks = chunk_text(text, size, overlap)
    col = db.get_or_create_collection(name=f"s{size}_o{overlap}", metadata={"hnsw:space": "cosine"})
    col.upsert(ids=[f"c{i}" for i in range(len(chunks))], documents=chunks, embeddings=embed(chunks))
    print(f"\n=== chunk size {size}, overlap {overlap}: {len(chunks)} chunks ===")
    for question, fact in tests:
        res = col.query(query_embeddings=embed([question]), n_results=min(3, len(chunks)))
        docs = res["documents"][0]
        print(f"  '{fact}' in top-1: {str(fact in docs[0]):5} | in top-3: {any(fact in d for d in docs)}")
