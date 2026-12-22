# Day 11 Notes - HuggingFace Hub (Week 3, Day 1)

## What I did
- Browsed the HuggingFace Hub and read a model card: Qwen2.5-Coder-3B-Instruct.
- Made a HuggingFace account and a fine-grained access token (only the permission to call Inference Providers). I never saved the token in a file; my script asks for it with getpass.
- Tried to call a hosted model from Python.

## What the model card told me
- 3.09B parameters, a 32,768-token context length, and an Instruct model (trained to follow instructions).
- It is a causal language model trained on about 5.5 trillion tokens of code and text.
- The Qwen2.5-Coder family is specialised for code, which is different from the general qwen2.5:3b I ran on Ollama.

## The hosted API attempts
- provider="auto" picked a provider (amazon-bedrock) that my installed huggingface_hub library did not know.
- Other providers failed with "not supported" or 404, because the library is older than the service, and HuggingFace has retired the old direct addresses.
- I switched to the OpenAI client with base_url https://router.huggingface.co/v1, the same trick as my Ollama client.
- Every model then returned error 402: hosted inference needs a verified payment card to get the small monthly free credit. I chose not to add a card.

## What I learned
- The Hub is the library of open models, and a model card shows size, context length and how to use it.
- A hosted API runs the model on someone else's servers and needs a token and often paid credits. A local model costs nothing but is limited by my laptop.
- Read the last line of an error: it gave the real reason each time.
- Libraries and services change fast, so I should check what my installed version supports.

## Problems I faced
- My Cursor updated to a new Agents layout. I got the classic layout back with Open Editor Window.
- A notebook file made empty by Cursor opened as plain text, so I used a Python script run from the terminal instead.
