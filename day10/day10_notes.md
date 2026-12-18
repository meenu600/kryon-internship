# Day 10 Notes - Mini Project: Tool-Calling Assistant (Week 2)

## What I built
The FlightAI assistant with three tools, shown in a Gradio chat window:
- get_ticket_price: reads a price from the SQLite table prices.
- set_ticket_price: writes or updates a price.
- book_flight: checks that the city has a price, then saves a booking in a bookings table, and returns a booking number.

## How it works
- Each tool has a JSON description (name, description, inputs). The model sees only that, never my code.
- The model decides which tool to call. My handle_tool_calls function picks the branch by name and runs my Python. A for loop handles several calls in one reply, and a while loop in chat handles several rounds.
- The model that worked was qwen2.5:3b. llama3.2 asked for tools but ignored the results (Day 9).
