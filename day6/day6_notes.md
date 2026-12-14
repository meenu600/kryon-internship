# Day 6 Notes - Gradio (Week 2, Day 1)

>> What I built
Web pages for my local Llama 3.2 (running on Ollama), made only with Python and Gradio:
1. A simple page around a shout() function (text in, capital letters out).
2. A chat page for Llama, first with return (answer arrives all at once), then streaming (word by word).
3. A page with a dropdown to choose between llama3.2 and deepseek-r1:1.5b.
4. A brochure generator page: company name + URL + model.
5. A temporary public link with share=True (tested with the shout page only, then closed with gr.close_all()).

>> How Gradio works
- A Gradio app is a function + input boxes + output boxes. gr.Interface(fn=..., inputs=..., outputs=...) builds the page and .launch() starts a small server on my own laptop.
- The order of inputs must match the order of the function's arguments. Swapping them would send the model name as the question.
- gr.Markdown shows formatted answers (bullets, bold). Examples and a title are added with examples= and title=.

>> return vs yield
- return hands back one value and ends the function. yield hands back a value, pauses, and can carry on.
- For streaming, my function yields the whole text so far each time (result += chunk...; yield result), so Gradio redraws the box and it looks typed.
- yield from passes along each piece from another generator one at a time, like a relay.

>> What I noticed
- Llama did not know today's date. The model only knows its training data and what is in the messages list.
- I asked "what is a token" and it explained crypto tokens. The model needs a specific question ("in a large language model").
- deepseek-r1:1.5b was slower and explained at a simpler level than llama3.2.
- In the brochure, the model again called Edward Donner an AI startup (it is a person's site, the startup is Nebula.io) and wrote a mission that I could not find on the page.
- It left placeholders like [LinkedIn Profile URL], because the scraper uses get_text(), which drops the link addresses.

>> What I learned
- share=True makes a public link that anyone can open while the app runs, so I only use it with
 >>Problems I faced
- The original notebook uses paid OpenAI and Claude models, so I skipped those cells and used an Ollama client instead.
