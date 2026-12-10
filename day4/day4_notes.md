# Day 4 Notes - Tokens, Scraping and Chaining

## Tokens
* A model reads tokens (chunks of text with ID numbers), not letters or words. Spaces belong to the token.
* Common words are one token (cat = 1). Rare or long words are split (banoffee = 2: "ban" + "offee", Chennai = 2: "Ch" + "ennai", antidisestablishmentarianism = 6).
* Cost and context limits are counted in tokens. Tokenizers are trained mostly on English, so some names and non-English words take more tokens.

## Scraping
* requests downloads a page's HTML. BeautifulSoup reads the tags so I can pull out only the text.
* Cleaning: I removed script, style, img and input tags and used get_text(). The page went from 111,019 bytes of HTML to 1,636 characters of text.
* I read scraper.py line by line. It also sets a browser-style User-Agent header and cuts the text to 2,000 characters.

## Chaining
* Chaining means splitting a job into small steps: call 1 extracts facts, call 2 writes a summary from only those facts.
* The summary added a claim that was not in the facts ("renowned expert"), so I need to check small models' output.

## Context window limits
* The Wikipedia page for Chennai was 164,392 characters, about 50,212 tokens. Trimming to the first 3,000 tokens gave facts only about the introduction.
* Chunking (summarising pieces from different parts, then combining) covered more topics: economy, geography, water issues and history.
* Ollama can silently cut text that does not fit its context window, so a long prompt may lose parts without an error.


