"""A Google ADK agent that remembers each user across conversations."""

import asyncio
import os
import sys
import uuid

from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from alexein.google_adk import AlexeinMemoryService

USER_ID = os.environ.get("APP_USER_ID", "google-adk-user")  # whose memory: set by your code, never the model

memory = AlexeinMemoryService()
agent = LlmAgent(
    name="assistant",
    model=os.environ.get("OPENAI_MODEL", "gpt-5-mini"),
    instruction="You are a helpful assistant. Answer in a few sentences.",
    before_model_callback=memory.recall,  # recall before the model
    after_agent_callback=memory.remember,  # save the turn
    tools=memory.tools(),  # memory_search and memory_open, for what recall did not bring
)
sessions = InMemorySessionService()
runner = Runner(agent=agent, app_name="memory-example", session_service=sessions, memory_service=memory)


async def main(message: str) -> None:
    session = await sessions.create_session(
        app_name="memory-example", user_id=USER_ID, session_id=f"conv-{uuid.uuid4().hex[:8]}"
    )
    reply = ""
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=session.id,
        new_message=types.Content(role="user", parts=[types.Part(text=message)]),
    ):
        if event.is_final_response() and event.content and event.content.parts:
            reply = "".join(part.text or "" for part in event.content.parts)
    print(f"you> {message}\nassistant> {reply}")


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "What do you remember about me?"))
