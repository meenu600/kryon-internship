# Day 3 Notes - Prompt Engineering

## What is zero-shot vs few-shot prompting? When did few-shot help me?
Zero-shot is a prompt with no examples. Few-shot is a prompt with 1-3 samples of what I want. Few-shot helped when I gave the model sample emails with the subject lines I wanted. It copied the pattern and gave me exactly the same style (short, no quotes, no "Subject:").

## What does temperature do? What did I see at 0 vs 1.5?
Temperature controls how predictable or creative the answer is. At 0 the coffee shop name was the same all 3 times ("Brewed Awakening"). At 1.5 the names varied, and one even had quotation marks I didn't ask for. Low temperature is good for facts and JSON. High temperature is better for creative ideas but can break the format.

## Why use JSON output, and what did json.loads() give me?
JSON gives answers in named fields so my code can use them and not just display them. json.loads() turned the model's text into a Python dictionary (type was dict), so I could pull out one field, like data["day"] gave "Friday".

## What did I learn from the guide: why say what you want and not only what to avoid?
Telling the model only what NOT to do is weak because it still has to guess what I want. Being specific about what I want (content, length, format) works much better.

## The task types I tried and what worked
- Writing (email subject lines): the vague prompt added extra words. A specific prompt with rules gave only the subject line, and few-shot examples matched the style.
- Extraction (JSON): pulled event, day, time and deadline out of an email.
- Classification: sorted a customer message into complaint, question or praise using temperature 0 and a fixed list of allowed answers.
- Rewriting: made an angry customer message polite and professional.

## Problems I faced
- On the rewrite task the model answered as the company (apologising) instead of rewriting my message. Fix: I wrote the system prompt as a clear list of rules (customer's point of view, keep every fact, 2 to 3 sentences, only the rewritten message). The voice was fixed, but it still added one sentence that wasn't in the original. Lesson: small models like Llama 3.2 need clear, specific rules, and I should fix one failure at a time.
