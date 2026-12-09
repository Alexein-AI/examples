"""An Agno agent that remembers each user across conversations."""

import os
import sys
import uuid

from agno.agent import Agent
from agno.models.openai import OpenAIResponses
from alexein.agno import AlexeinMemory

USER_ID = os.environ.get("APP_USER_ID", "agno-user")  # whose memory: set by your code, never the model

memory = AlexeinMemory()
agent = Agent(
    name="Assistant",
    model=OpenAIResponses(id=os.environ.get("OPENAI_MODEL", "gpt-5-mini")),
    instructions=memory.instructions("You are a helpful assistant. Answer in a few sentences."),
    tools=[memory.tools()],  # memory_search and memory_open, for what recall did not bring
    pre_hooks=[memory.recall],  # recall before the model
    post_hooks=[memory.remember],  # save the turn
)


def main(message: str) -> None:
    result = agent.run(message, user_id=USER_ID, session_id=f"conv-{uuid.uuid4().hex[:8]}")
    print(f"you> {message}\nassistant> {result.content}")


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "What do you remember about me?")
