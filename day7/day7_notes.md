# Day 7 Notes - Chatbot with Conversation History (Week 2, Day 2)

>> What I built
A chat window for my local Llama 3.2 using gr.ChatInterface, then improved it step by step:
1. A fake chat function that always says "bananas", to see how Gradio calls my function.
2. A real chat with Llama that remembers earlier messages.
3. A streaming version (typing effect).
4. A clothes-store assistant, made by changing only the system message.
5. A version where the code adds an extra rule when the customer mentions "belt".
6. A version that counts tokens each turn.

>> How the chat works
- Gradio calls my function (a callback) on every message with two things: message (the new one) and history (everything before it).
- On my first message history was [], because it holds only earlier messages.
- Each item in history is a dictionary with role (user or assistant) and content, the same format as the messages list from Day 2. It also has metadata and options, which the model does not need.
- I rebuild the list with [{"role": h["role"], "content": h["content"]} for h in history], then send system message + history + new message.

>>Why the bot remembers
- The model has no memory. My function resends the whole conversation every turn, so the model reads it again. It remembered my name and could "make it shorter" because history was in the messages list.

>> Streaming
- The typing effect needs both stream=True in the API call and yield response in the function. Without yield, I would see nothing until the end.

>> System message
- The system message gives the bot a job (a clothes store assistant). I can add rules with +=, and the code can add a rule only for some messages, for example if "belt" in message.lower().
- Weakness: this is a keyword match. It misses other words such as "waist strap" or a typo like "blet".

>>Tokens
- Every turn resends the whole history, so the tokens sent grow with each turn, especially with long answers. This matters for cost, speed and the context window


