import time
from transformers import pipeline
from openai import OpenAI

TEXT = """Large language models read text as tokens, small chunks of words. During training they learn to predict the next token
from huge amounts of text. After that, they are tuned to follow instructions so they can answer questions, summarise documents
and write code. A model has a fixed context window, which limits how many tokens it can read at once. Bigger models are usually
more capable but need more memory and time, so many teams use smaller open models that run on their own hardware."""

def ask_ollama(prompt):
    try:
        c = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
        t = time.time()
        r = c.chat.completions.create(model="llama3.2", messages=[{"role": "user", "content": prompt}], max_tokens=150)
        return r.choices[0].message.content, time.time() - t
    except Exception as e:
        return f"(Ollama not available: {str(e)[:80]})", 0

# ---------- Part A: text generation ----------
print("=== A. TEXT GENERATION (Qwen2.5-0.5B-Instruct, local) ===")
try:
    t = time.time()
    gen = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")
    print(f"model loaded in {time.time() - t:.1f}s")
    messages = [{"role": "user", "content": "Explain what a token is in a language model, in 2 sentences."}]
    t = time.time()
    out = gen(messages, max_new_tokens=120)
    print(out[0]["generated_text"][-1]["content"])
    print(f"-> generated in {time.time() - t:.1f}s\n")
except Exception as e:
    print("Part A failed:", str(e)[:300], "\n")

print("--- same question to llama3.2 on Ollama ---")
answer, secs = ask_ollama("Explain what a token is in a language model, in 2 sentences.")
print(answer)
print(f"-> {secs:.1f}s\n")

# ---------- Part B: summarization ----------
print("=== B. SUMMARIZATION (distilbart-cnn-12-6, local) ===")
try:
    t = time.time()
    summ = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
    print(f"model loaded in {time.time() - t:.1f}s")
    t = time.time()
    print(summ(TEXT, max_length=60, min_length=20, do_sample=False)[0]["summary_text"])
    print(f"-> summarised in {time.time() - t:.1f}s\n")
except Exception as e:
    print("Part B failed:", str(e)[:300], "\n")

print("--- same text to llama3.2 on Ollama ---")
answer, secs = ask_ollama("Summarise this in 2 sentences:\n" + TEXT)
print(answer)
print(f"-> {secs:.1f}s")
