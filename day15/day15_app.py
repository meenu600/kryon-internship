import gradio as gr
from day15_rag import build_index, answer_with_docs

build_index()

def chat(message, history):
    answer, sources = answer_with_docs(message)
    return answer + "\n\n_Best source: " + sources[0] + "_"

gr.ChatInterface(
    fn=chat,
    type="messages",
    title="FlightAI Support (RAG)",
    examples=["How much does a small pet cost in the cabin?", "When does check-in close?"],
).launch()
