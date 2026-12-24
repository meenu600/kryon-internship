import chromadb
from day14_common import text, chunk_text, embed

chunks = chunk_text(text, size=200, overlap=50)
vectors = embed(chunks)

db = chromadb.PersistentClient(path="week3/chroma_day14")
collection = db.get_or_create_collection(name="flightai", metadata={"hnsw:space": "cosine"})

collection.upsert(
    ids=[f"chunk-{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=vectors,
)
print("stored:", collection.count(), "chunks\n")

question = "How much does it cost to cancel a ticket?"
result = collection.query(query_embeddings=embed([question]), n_results=3)

print("Question:", question, "\n")
for doc, dist, id_ in zip(result["documents"][0], result["distances"][0], result["ids"][0]):
    print(f"distance {dist:.2f}  {id_}: {doc[:80]}...")
