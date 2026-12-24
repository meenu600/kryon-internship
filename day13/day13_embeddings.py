import numpy as np
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
EMBED_MODEL = "nomic-embed-text"

def embed(texts):
    r = client.embeddings.create(model=EMBED_MODEL, input=texts)
    return np.array([d.embedding for d in r.data])

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

# ---------- A. What does an embedding look like? ----------
print("=== A. AN EMBEDDING ===")
v = embed(["The cat sat on the mat"])[0]
print("numbers in one embedding:", len(v))
print("first 5 numbers:", [round(float(x), 3) for x in v[:5]], "\n")

# ---------- B. Similar meaning = high score ----------
print("=== B. SIMILARITY ===")
pairs = [
    ("The cat sat on the mat", "A kitten is resting on the rug"),
    ("The cat sat on the mat", "Stock prices fell sharply today"),
    ("How much is a plane ticket?", "What does a flight cost?"),
]
for a, b in pairs:
    va, vb = embed([a, b])
    print(f"{cosine(va, vb):.2f}  |  {a}  <->  {b}")
print()

# ---------- C. Search by meaning ----------
print("=== C. SEARCH BY MEANING ===")
docs = [
    "Our store sells leather belts and suspenders in black and brown.",
    "Hats are 60 percent off this week and most other items are 50 percent off.",
    "A return ticket to London costs 799 dollars.",
    "Shoes are not on sale today.",
    "Flights to Tokyo take about 14 hours with one stop.",
]
doc_vectors = embed(docs)

queries = [
    "something to hold up my trousers",
    "how long is the trip to Japan",
    "cheap headwear",
]
for q in queries:
    qv = embed([q])[0]
    scores = sorted(((cosine(qv, dv), d) for dv, d in zip(doc_vectors, docs)), reverse=True)
    print(f"Question: {q}")
    for s, d in scores[:2]:
        print(f"   {s:.2f}  {d}")
    print("   keyword check ('belt' in question):", "belt" in q.lower(), "\n")

# ---------- D. The RAG loop ----------
print("=== D. RAG: WITHOUT vs WITH retrieved text ===")
question = "Do you have something to hold up my trousers?"
qv = embed([question])[0]
best = max(zip(doc_vectors, docs), key=lambda p: cosine(qv, p[0]))[1]
print("Retrieved:", best, "\n")

def ask(prompt):
    r = client.chat.completions.create(model="llama3.2", messages=[{"role": "user", "content": prompt}], max_tokens=100)
    return r.choices[0].message.content

print("WITHOUT context:", ask(question + " Answer in one sentence.\n"), "\n")
print("WITH context:", ask("Answer using only this information: " + best + "\nQuestion: " + question + "\nAnswer in one sentence."))
