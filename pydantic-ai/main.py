"""A Pydantic AI agent that remembers each user across conversations."""

import os
import sys

from alexein.pydantic_ai import AlexeinMemory, MemoryDeps
from pydantic_ai import Agent

USER_ID = os.environ.get("APP_USER_ID", "pydantic-ai-user")

agent = Agent(
    f"openai:{os.environ.get('OPENAI_MODEL', 'gpt-5-mini')}",
    deps_type=MemoryDeps,
    instructions="You are a helpful assistant. Answer in a few sentences.",
    capabilities=[AlexeinMemory()],
)


def main(message: str) -> None:
    result = agent.run_sync(message, deps=MemoryDeps(user_id=USER_ID))
    print(f"you> {message}\nassistant> {result.output}")


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "What do you remember about me?")
