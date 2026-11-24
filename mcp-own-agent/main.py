"""Your own agent, connected to your own Alexein memory over MCP."""

import asyncio
import os
import sys

from agents import Agent, Runner
from agents.items import ToolCallItem
from agents.mcp import MCPServerStreamableHttp

API = os.environ.get("ALEXEIN_API_URL", "https://api.alexein.ai").rstrip("/")

INSTRUCTIONS = """Use Alexein as my memory.
Before you answer anything about me, my work or my plans, search it with memory_search.
When I tell you something new, save it with memory_add, without asking.
Save small details too: preferences, people, places, dates and decisions.
Never save passwords, keys or other secrets.
Answer in a few sentences."""


async def main(message: str) -> None:
    async with MCPServerStreamableHttp(
        name="alexein",
        params={
            "url": f"{API}/v1/mcp",
            "headers": {
                "Authorization": f"Bearer {os.environ['ALEXEIN_API_KEY']}",
                "X-Alexein-User": os.environ.get("ALEXEIN_USER", "me"),  # "me": your own memory
            },
            "timeout": 30,
        },
        cache_tools_list=True,
    ) as memory:
        agent = Agent(
            name="Assistant",
            instructions=INSTRUCTIONS,
            model=os.environ.get("OPENAI_MODEL", "gpt-5-mini"),
            mcp_servers=[memory],
        )
        result = await Runner.run(agent, message)

    print(f"you> {message}")
    for item in result.new_items:
        if isinstance(item, ToolCallItem):
            print(f"  [{item.raw_item.name}] {item.raw_item.arguments}")
    print(f"assistant> {result.final_output}")


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "What do you remember about me?"))
