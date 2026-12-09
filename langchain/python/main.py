"""A LangChain agent that remembers each user across conversations."""

import os
import sys
import uuid

from alexein.langchain import AlexeinMiddleware, MemoryContext
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

USER_ID = os.environ.get("APP_USER_ID", "langchain-user")  # whose memory: set by your code, never the model

agent = create_agent(
    ChatOpenAI(model=os.environ.get("OPENAI_MODEL", "gpt-5-mini")),
    system_prompt="You are a helpful assistant. Answer in a few sentences.",
    middleware=[AlexeinMiddleware()],  # recall before the model, save after the run, memory tools
    context_schema=MemoryContext,
)

if __name__ == "__main__":
    message = " ".join(sys.argv[1:]) or "What do you remember about me?"
    out = agent.invoke(
        {"messages": [{"role": "user", "content": message}]},
        config={"configurable": {"thread_id": f"conv-{uuid.uuid4().hex[:8]}"}},  # each run, a new conversation
        context={"user_id": USER_ID},
    )
    print(f"you> {message}\nassistant> {out['messages'][-1].text}")
