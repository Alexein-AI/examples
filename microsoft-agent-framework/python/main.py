"""A Microsoft Agent Framework agent that remembers each user across conversations."""

import asyncio
import os
import sys
import uuid

from agent_framework import Agent
from agent_framework.openai import OpenAIChatCompletionClient
from alexein.agent_framework import AlexeinContextProvider

USER_ID = os.environ.get("APP_USER_ID", "agent-framework-user")  # whose memory: set by your code, never the model

model = OpenAIChatCompletionClient(
    model=os.environ.get("OPENAI_MODEL", "gpt-5-mini"),
    api_key=os.environ["OPENAI_API_KEY"],
)
memory = AlexeinContextProvider(user_id=USER_ID)
agent = Agent(
    model,
    instructions="You are a helpful assistant. Answer in a few sentences.",
    name="Assistant",
    context_providers=[memory],  # recall before the model, save the turn after the run
    tools=memory.tools(),  # memory_search and memory_open, for what recall did not bring
)


async def main(message: str) -> None:
    session = agent.create_session(session_id=f"conv-{uuid.uuid4().hex[:8]}")
    result = await agent.run(message, session=session)
    print(f"you> {message}\nassistant> {result.text}")


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "What do you remember about me?"))
