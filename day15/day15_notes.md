# Day 15 Notes - Mini Project: RAG Question-Answering App (Week 3)

## What I built

A FlightAI support assistant that answers from my own documents:

1. A knowledge base: 5 small text files (baggage, refunds, pets, check-in, loyalty) with made-up airline policies the model has never seen.
2. Indexing: each file is chunked, embedded with nomic-embed-text and stored in ChromaDB with its source file name.
3. RAG: for a question, retrieve the top 3 chunks, put them into the system prompt, and tell llama3.2 to answer using only that context (and to say it does not know otherwise).
4. A Gradio chat window that shows the best source file under each answer.

## Results: 5 test questions, with and without the documents

* Pet in cabin: without = "$100 to $200 or more" (made up), with = $60 (correct).
* Online check-in closes (international): without = does not know, with = 90 minutes before departure (correct).
* SkyPoints for a free domestic ticket: without = cannot verify, with = 20,000 (correct).
* Change the name on a ticket: without = "$5 to $50 or more" (vague), with = 25 dollars, 48 hours before (correct).
* Do service dogs fly free: without = said they do not (wrong for this airline), with = yes, free in the cabin (correct).
* 5 of 5 correct with documents. The first retrieved source was the right file every time.

## What I learned

* RAG = retrieve, then inject into the prompt, then generate. Without documents the model either bluffs with generic numbers or says it does not know. With them it answers from the facts.
* The prompt rule "use only the context, otherwise say you don't know" is what stops bluffing.
* With only 5 chunks and k=3, the 2nd and 3rd retrieved sources were mostly noise.

## Limits

* My knowledge base is tiny, the test had only 5 questions, and the model is small, so this proves the idea and not that it works at scale.
* The chat function ignores history, so a follow-up like "and the second one?" cannot work, because retrieval only sees the latest message.

## 

