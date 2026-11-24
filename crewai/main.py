"""A CrewAI crew whose memory is the user's own, kept in Alexein."""

import os
import sys

from alexein.crewai import AlexeinMemory
from crewai import Agent, Crew, Task

USER_ID = os.environ.get("APP_USER_ID", "crewai-user")  # whose memory: set by your code, never the model

memory = AlexeinMemory()

planner = Agent(
    role="Travel planner",
    goal="Plan trips that fit what this traveller likes",
    backstory="You plan short trips and remember each traveller's tastes from one trip to the next.",
    llm=os.environ.get("OPENAI_MODEL", "gpt-5-mini"),
)

plan = Task(
    description="The traveller says: {request}\nWrite a short plan for them, in at most eight lines.",
    expected_output="A short trip plan that respects what the traveller likes and dislikes.",
    agent=planner,
)

# CrewAI recalls the user's memory before the task and saves what the task found after it.
crew = Crew(agents=[planner], tasks=[plan], memory=memory, before_kickoff_callbacks=[memory.whose])

if __name__ == "__main__":
    request = " ".join(sys.argv[1:]) or "Plan me a weekend away."
    result = crew.kickoff(inputs={"user_id": USER_ID, "request": request})
    print(f"\nyou> {request}\nplanner> {result.raw}")
