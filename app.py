import os
from typing import TypedDict

from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI

os.environ["GOOGLE_API_KEY"] = "A234xxx......."

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

class State(TypedDict):
    question: str
    answer: str

def chatbot(state):
    response = llm.invoke(state["question"])

    return {
        "question": state["question"],
        "answer": response.content
    }

graph = StateGraph(State)

graph.add_node("chatbot", chatbot)

graph.set_entry_point("chatbot")

graph.add_edge("chatbot", END)
app = graph.compile()
while True:
    question = input("Ask Question: ")
    if question.lower() == "exit":
        break
    result = app.invoke({
        "question": question
    })
    print("\nAnswer:")
    print(result["answer"])