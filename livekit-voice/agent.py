"""A LiveKit voice agent that remembers what each caller said in earlier calls."""

from alexein_livekit import AlexeinMemory, AlexeinMemoryAgent
from livekit.agents import AgentServer, AgentSession, JobContext, JobProcess, cli
from livekit.plugins import silero

INSTRUCTIONS = (
    "You are a friendly voice assistant. Keep replies to one or two short sentences. "
    "Use what you remember about the caller where it helps, without reciting it."
)


def prewarm(proc: JobProcess) -> None:
    proc.userdata["vad"] = silero.VAD.load()


server = AgentServer(setup_fnc=prewarm)


@server.rtc_session()
async def entrypoint(ctx: JobContext) -> None:
    # Your own id for the caller, which your backend puts in the dispatch's metadata.
    memory = AlexeinMemory.from_job(ctx, metadata_key="alexein_user_id")
    await ctx.connect()
    if memory.user_id is None:  # none dispatched: one memory per LiveKit identity
        memory.bind(participant=await ctx.wait_for_participant())

    session = AgentSession(
        stt="deepgram/nova-3",
        llm="openai/gpt-5-mini",
        tts="cartesia/sonic-3",
        vad=ctx.proc.userdata["vad"],
    )
    memory.attach(session)  # saves every turn of this call, for the next one
    await session.start(room=ctx.room, agent=AlexeinMemoryAgent(memory, instructions=INSTRUCTIONS))
    await session.generate_reply(instructions="Greet the caller briefly.")


if __name__ == "__main__":
    cli.run_app(server)
