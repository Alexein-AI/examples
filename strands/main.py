"""A Strands agent that remembers each user across conversations."""

import os
import sys

from alexein.strands import AlexeinHooks
from strands import Agent
from strands.models.openai_responses import OpenAIResponsesModel

USER_ID = os.environ.get("APP_USER_ID", "strands-user")  # whose memory: set by your code, never the model


def main(message: str) -> None:
    memory = AlexeinHooks(user_id=USER_ID)
    agent = Agent(
        name="Assistant",
        model=OpenAIResponsesModel(model_id=os.environ.get("OPENAI_MODEL", "gpt-5-mini")),
        system_prompt="You are a helpful assistant. Answer in a few sentences.",
        hooks=[memory],  # recall before each invocation, save the turn after it
        tools=memory.tools(),  # memory_search and memory_open, for what recall did not bring
        callback_handler=None,
    )
    result = agent(message)
    print(f"you> {message}\nassistant> {str(result).strip()}")


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "What do you remember about me?")
