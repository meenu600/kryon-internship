from day15_rag import answer_without_docs, answer_with_docs

questions = [
    "How much does it cost to bring a small pet in the cabin?",
    "When does online check-in close for international flights?",
    "How many SkyPoints do I need for a free domestic ticket?",
    "How much does it cost to change the name on a ticket?",
    "Do service dogs fly free?",
]

for q in questions:
    print("=" * 70)
    print("Q:", q)
    print("\nWITHOUT documents:", answer_without_docs(q))
    ans, sources = answer_with_docs(q)
    print("\nWITH documents:   ", ans)
    print("   sources used:", sources)
