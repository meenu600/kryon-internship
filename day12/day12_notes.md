# Day 12 Notes - HuggingFace Pipelines (Week 3, Day 2)

## What I did

* Used the transformers pipeline() shortcut to run open-source models on my own laptop, with no token or credits.
* Ran a text-generation model (Qwen2.5-0.5B-Instruct) and a summarization model (distilbart-cnn-12-6), then asked my Ollama llama3.2 the same things to compare.

## How pipeline() works

* I give it a task ("text-generation", "summarization") and a model name from the Hub. It downloads the model once, then handles the tokenizer and the model for me.
* The text-generation model takes a chat-style messages list and returns the whole conversation, so the answer is the last item.
* The summarization model is not a chat model. It only shortens the text I give it.

## What I saw

* Model load time and generation time for Qwen 0.5B:
* Summarization time:
* Quality of the small model compared with llama3.2:

## What I learned

* Open models can run for free on my own laptop, but they are limited by my hardware, so smaller models are weaker and slower to start.
* Closed or hosted models are easier and stronger but need an account, credits and an internet connection, and my data goes to someone else's servers.
* Different tasks use different kinds of model (chat vs summarization).



