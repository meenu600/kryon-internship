# Day 9 Notes - Tool / Function Calling (Week 2, Day 4)

## What I built

An airline assistant (FlightAI) chatbot that can call my own Python functions:

1. A get\_ticket\_price function with a price dictionary, described to the model in JSON.
2. The loop: send question + tools, check finish\_reason, run the tool, send the result back as a "tool" message, let the model write the final answer.
3. handle\_tool\_calls with a for loop (several tool calls in one reply) and a while loop in chat (several rounds).
4. A SQLite database (prices.db) instead of the dictionary.
5. A second tool, set\_ticket\_price, so the chatbot can write a price and read it back.

## How tool calling works

* The model cannot run code. It only asks: finish\_reason is "tool\_calls", and the request has the tool name and arguments as JSON text.
* My code runs the function (the "Tool called..." print proves it), then sends the result back with role "tool" and the tool\_call\_id.
* The model only sees the description of each tool (name, description, inputs), never my Python code.

## What I noticed

* The plain chatbot did not say "I don't know". It bluffed that prices vary.
* With llama3.2 the model asked for the tool correctly and the tool returned $799, but the final answer ignored it. Fixes A, B and C (tools in the last call, a name field, a stronger system message) did not help, and a plain-text version also failed. With qwen2.5:3b, the same code worked, so the weak link was the model.
* In the set\_ticket\_price description I left the name as \_\_\_\_, so the model asked for a tool called \_\_\_\_ and nothing ran. The name in the description must match my function and my elif exactly.
* For an unknown city the tool returns "no price data", and the bot says it does not know instead of inventing a price.
* A chatbot that can change data needs care: anyone could ask it to set a price to $1.



## Problems I faced

* I pasted a terminal command (ollama pull) into a notebook cell and got a SyntaxError. Terminal commands go in the terminal.
* Old Gradio windows kept the old chat function, so I use gr.close\_all() before launching a new one.
* The original notebook uses paid OpenAI models, so I used Ollama and removed reasoning\_effort.

