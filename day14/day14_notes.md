# Day 14 Notes - Vector Store with ChromaDB (Week 3, Day 4)

## What I built

Step by step, a small search over an airline policy text:

1. Chunking: cut the text into overlapping pieces (554 characters became 4 chunks of 200 with 50 overlap).
2. Embedding: turned each chunk and the question into vectors with nomic-embed-text (768 numbers each) and ranked them by cosine similarity by hand.
3. ChromaDB: stored the chunks and vectors in a collection (PersistentClient, upsert) and queried the top 3.
4. Tuning: compared chunk sizes 100, 200 and 300 with three test questions.

## What I saw

* Overlap kept facts whole: "50 dollars" was cut in chunk 1 but whole in chunk 0, and "100 dollars" was cut in chunk 1 but whole in chunk 2.
* For "How much does it cost to cancel a ticket?" the ranking was chunk 1 (0.74), chunk 2 (0.70), chunk 0 (0.54), chunk 3 (0.50). The top-1 chunk held a cut-off number, so giving the model only one chunk could give a wrong answer.
* ChromaDB gave the same order as my own cosine ranking. It reports distance, which is 1 minus similarity.
* Tuning, top-1 correct: size 100 = 2 of 3, size 200 = 1 of 3, size 300 = 3 of 3. The top-3 was always correct.

## What I learned

* Chunking is needed because one embedding per whole document is too blurry. Overlap keeps a fact whole in at least one chunk.
* A vector database stores text, vectors and ids, and finds the nearest vectors to a question quickly. It saves to disk, so it can be reused.
* My tuning test was weak: with 3 chunks, the top-3 was the whole text, the text was tiny, and only 3 questions. The real lesson is to measure with test questions, and to retrieve several chunks and not just one.
* Cutting by character count slices through words, so real systems cut at sentence or paragraph boundaries.



