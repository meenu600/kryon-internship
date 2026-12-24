import numpy as np
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

text = """FlightAI baggage policy. Each passenger may bring one cabin bag up to 7 kg and one personal item. Checked bags cost 30 dollars for the first bag and 50 dollars for the second. Bags over 23 kg are charged an extra 40 dollars. FlightAI refund policy. Tickets can be cancelled free of charge within 24 hours of booking. After that, cancellations cost 100 dollars. Refunds are paid to the original payment method within 10 working days. FlightAI pets policy. Small pets in carriers can travel in the cabin for 60 dollars. Pets over 8 kg must travel as cargo."""

def chunk_text(text, size, overlap):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

def embed(texts):
    r = client.embeddings.create(model="nomic-embed-text", input=texts)
    return [d.embedding for d in r.data]

def cosine(a, b):
    a, b = np.array(a), np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
