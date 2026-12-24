text = """FlightAI baggage policy. Each passenger may bring one cabin bag up to 7 kg and one personal item. Checked bags cost 30 dollars for the first bag and 50 dollars for the second. Bags over 23 kg are charged an extra 40 dollars. FlightAI refund policy. Tickets can be cancelled free of charge within 24 hours of booking. After that, cancellations cost 100 dollars. Refunds are paid to the original payment method within 10 working days. FlightAI pets policy. Small pets in carriers can travel in the cabin for 60 dollars. Pets over 8 kg must travel as cargo."""

def chunk_text(text, size, overlap):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

chunks = chunk_text(text, size=200, overlap=50)

print("text length:", len(text), "characters")
print("number of chunks:", len(chunks), "\n")
for i, c in enumerate(chunks):
    print(f"--- chunk {i} ({len(c)} characters) ---")
    print(c, "\n")
