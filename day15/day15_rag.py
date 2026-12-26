import os, glob
import chromadb
from openai import OpenAI
from day14_common import chunk_text, embed

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
MODEL = "llama3.2"
KB_FOLDER = "week3/kb"
DB_PATH = "week3/chroma_day15"

db = chromadb.PersistentClient(path=DB_PATH)
collection = db.get_or_create_collection(name="flightai_kb", metadata={"hnsw:space": "cosine"})

def build_index():
    ids, docs, metas = [], [], []
    for path in sorted(glob.glob(os.path.join(KB_FOLDER, "*.txt"))):
        name = os.path.basename(path)
        with open(path, encoding="utf-8-sig") as f:
            content = f.read()
        for i, chunk in enumerate(chunk_text(content, 400, 80)):
            ids.append(f"{name}-{i}")
            docs.append(chunk)
            metas.append({"source": name})
    collection.upsert(ids=ids, documents=docs, embeddings=embed(docs), metadatas=metas)
    return len(docs)

def retrieve(question, k=3):
    res = collection.query(query_embeddings=embed([question]), n_results=k)
    return list(zip(res["documents"][0], [m["source"] for m in res["metadatas"][0]]))

def answer_without_docs(question):
    r = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": question + " Answer in one or two sentences."}],
        max_tokens=80,
    )
    return r.choices[0].message.content

def answer_with_docs(question, k=3):
    hits = retrieve(question, k)
    context = "\n\n".join(f"[{src}]\n{doc}" for doc, src in hits)
    system = ("You are a FlightAI support assistant. Answer using ONLY the context below. "
              "If the context does not contain the answer, say you don't know. "
              "Answer in one or two sentences.\n\nContext:\n" + context)
    r = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": question}],
        max_tokens=80,
    )
    return r.choices[0].message.content, [src for _, src in hits]
