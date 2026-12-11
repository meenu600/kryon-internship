# Day 5 Notes - AI Brochure Generator (Week 1 Mini Project)

>> What I built
A tool that takes a company name and website and writes a brochure about it:
1. Scrape all the links on the homepage (fetch_website_links).
2. Call 1: the model picks the relevant links and replies in JSON (one-shot example in the prompt).
3. Scrape the landing page and each chosen page (fetch_website_contents).
4. Call 2: the model writes the brochure in markdown from that text.
5. Streaming (stream=True) shows the brochure word by word instead of all at once.

>> Changes I made to run it for free on Ollama
- MODEL = "llama3.2" and a client with base_url http://localhost:11434/v1, instead of a paid OpenAI key.
- Removed reasoning_effort, which Ollama does not use.
- Used temperature=0 for the link-picking call so the choice is steady.

>>What I noticed
- The link picker listed the homepage twice (as "company page" and "careers page"), though the site has no careers page. It probably copied the example in the prompt.
- It picked a LinkedIn link, but that section came back empty ("No title found"), because LinkedIn blocks scrapers.
- The text sent to the model was 7,130 characters, but the brochure prompt cuts it to 5,000, so the end is lost.
- The brochure mixed up Ed's personal site with his company Nebula.io.
- My check with word in text showed Innovation, Collaboration and Empowerment were not in the text, so the "Our Values" section was invented. The values also changed between two runs, which is another sign they were made up.
- Streaming takes about the same total time, but words appear straight away, so it feels faster.
- In the humorous version, adding "only if the pages contain that information, do not invent anything" removed the fake values and careers page. It was still not very funny, because Llama 3.2 is a small model.

>> What I learned
- In a chain, a weak early step (the link picker) spoils the later steps. Fix the input first, then tune the prompt.
- Always fact-check LLM output. A brochure from a small model is a first draft, not something to send.
- A prompt that says exactly what to do and what not to invent helps, but it cannot fix wrong input.
- A word-in-text check is a quick way to test whether the model made something up. It is case-sensitive, so it is a rough test.

>>Problems I faced
- The original notebook uses a paid OpenAI model, so I replaced it with Ollama and edited the functions that used reasoning_effort.

