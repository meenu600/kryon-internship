# Day 1 Notes - LLM Engineering Internship

## What I set up
- Installed Cursor, uv and Ollama (Windows, 16 GB RAM)
- Ran Llama 3.2 locally through Ollama
- Downloaded Ed Donner's llm_engineering repo and ran `uv sync` to install its libraries

## What I built
A website summariser:
1. `fetch_website_contents(url)` from scraper.py gets the page text
2. A system prompt (the AI's job and tone) and a user prompt (the request) are put into a messages list
3. The messages are sent to Llama 3.2 and the reply is displayed

I also built a small email subject-line generator using the same pattern.

## What I learned
- Local models (Ollama) are free and private but slower and limited by my laptop. Cloud APIs are faster and stronger but cost money per call.
- Only one line changes to switch between them: `base_url='http://localhost:11434/v1'` points the OpenAI client to my own computer.
- System prompt = the AI's role. User prompt = the actual request.

## Problems I faced
- The first cell run took a very long time and the notebook froze. I stopped it, but the kernel restart then got stuck too.
  - Fix: I reloaded the Cursor window (Ctrl + Shift + P, then "Developer: Reload Window"), re-selected the .venv kernel, and the cells ran normally.
  - Lesson: the first run is slow because the kernel starts and loads big libraries. Wait it out and don't press stop.
- My virtual environment was first created in the parent Intership folder and not inside the repo folder.
  - Fix: I opened llm_engineering-main as the project folder in Cursor and ran `uv sync` there to create a new .venv with the right libraries.
- The course notebook uses OpenAI, which needs a paid API key.
  - Fix: I used the Ollama version (day1_with_ollama.ipynb), which sends the same kind of requests to Llama 3.2 on my own laptop for free.
