"""An OpenAI Agents SDK agent that remembers each user across conversations."""

import asyncio
import os
import sys
import uuid

from agents import Agent, RunConfig, Runner
from alexein.openai_agents import AlexeinMemory, MemoryContext

USER_ID = os.environ.get("APP_USER_ID", "openai-agents-user")  # whose memory: set by your code, never the model

memory = AlexeinMemory()
agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant. Answer in a few sentences.",
    model=os.environ.get("OPENAI_MODEL", "gpt-5-mini"),
    tools=memory.tools(),  # memory_search and memory_open, for what recall did not bring
)


async def main(message: str) -> None:
    result = await Runner.run(
        agent,
        message,
        context=MemoryContext(user_id=USER_ID, session_id=f"conv-{uuid.uuid4().hex[:8]}"),
        run_config=RunConfig(call_model_input_filter=memory.recall),  # recall before the model
    )
    await memory.remember(result)  # save the turn
    print(f"you> {message}\nassistant> {result.final_output}")


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "What do you remember about me?"))
