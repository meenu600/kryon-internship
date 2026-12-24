# Day 13 Notes - RAG and Embeddings (Week 3, Day 3)

## The ideas

* RAG = Retrieval-Augmented Generation: retrieve the relevant pieces of my documents, put them into the prompt with the question, and let the model answer from them.
* I cannot paste all my documents into every prompt because of the context window and the token cost (Days 4 and 7).
* An embedding turns text into a list of numbers where similar meaning gives similar numbers. Cosine similarity measures how close two embeddings are: about 1 is the same meaning and about 0 is unrelated.
* A RAG app cuts documents into chunks, embeds each chunk, stores the vectors in a vector database, then finds the closest chunks to the question.

## What I saw

* One embedding has this many numbers:
* Similarity scores in part B (highest and lowest pair):
* Did the search find the belts sentence for "something to hold up my trousers"?
* Answer without context vs with context:

## What I learned

* Embedding search finds text by meaning, so it works when the question uses different words (trousers vs belts). A keyword check like "belt" in message would miss it, which was the weakness I noted on Day 7.
* RAG fixes the bluffing problem from Day 9, because the model answers from retrieved text instead of guessing.



