"""A LangGraph agent that remembers each user across conversations."""

import os
import sys
import uuid

from alexein.langgraph import AlexeinMemory, MemoryContext, MemoryState
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph

USER_ID = os.environ.get("APP_USER_ID", "langgraph-user")  # whose memory: set by your code, never the model

memory = AlexeinMemory()
model = ChatOpenAI(model=os.environ.get("OPENAI_MODEL", "gpt-5-mini"))


def agent(state: MemoryState) -> dict:
    system = "You are a helpful assistant. Answer in a few sentences.\n\n" + memory.prompt(state)
    return {"messages": [model.invoke([SystemMessage(system), *state["messages"]])]}


builder = StateGraph(MemoryState, context_schema=MemoryContext)
builder.add_node("recall", memory.recall)  # what memory holds for the latest message
builder.add_node("agent", agent)
builder.add_node("remember", memory.remember)  # save the turn
builder.add_edge(START, "recall")
builder.add_edge("recall", "agent")
builder.add_edge("agent", "remember")
builder.add_edge("remember", END)
graph = builder.compile()

if __name__ == "__main__":
    message = " ".join(sys.argv[1:]) or "What do you remember about me?"
    out = graph.invoke(
        {"messages": [HumanMessage(message)]},
        config={"configurable": {"thread_id": f"conv-{uuid.uuid4().hex[:8]}"}},  # each run, a new conversation
        context={"user_id": USER_ID},
    )
    print(f"you> {message}\nassistant> {out['messages'][-1].text}")
