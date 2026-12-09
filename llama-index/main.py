"""A LlamaIndex agent that remembers each user across conversations."""

import asyncio
import os
import sys
import uuid

from alexein.llama_index import AlexeinMemoryBlock
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.memory import Memory
from llama_index.llms.openai import OpenAI

USER_ID = os.environ.get("APP_USER_ID", "llama-index-user")  # whose memory: set by your code, never the model


async def main(message: str) -> None:
    block = AlexeinMemoryBlock(user_id=USER_ID, author="Assistant")
    # Each run is a new conversation, with the user's memory in it.
    memory = Memory.from_defaults(session_id=f"conv-{uuid.uuid4().hex[:8]}", memory_blocks=[block])
    agent = FunctionAgent(
        llm=OpenAI(model=os.environ.get("OPENAI_MODEL", "gpt-5-mini")),
        system_prompt="You are a helpful assistant. Answer in a few sentences.",
        tools=block.tools(),  # memory_search and memory_open, for what recall did not bring
    )
    response = await agent.run(message, memory=memory)  # recalled before the model, saved when it ends
    print(f"you> {message}\nassistant> {response}")


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "What do you remember about me?"))
