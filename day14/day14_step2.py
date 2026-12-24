from day14_common import text, chunk_text, embed, cosine

chunks = chunk_text(text, size=200, overlap=50)
vectors = embed(chunks)
print(len(chunks), "chunks ->", len(vectors), "vectors, each with", len(vectors[0]), "numbers\n")

question = "How much does it cost to cancel a ticket?"
qv = embed([question])[0]

scores = sorted(((cosine(qv, v), i) for i, v in enumerate(vectors)), reverse=True)
print("Question:", question, "\n")
for s, i in scores:
    print(f"{s:.2f}  chunk {i}: {chunks[i][:70]}...")
