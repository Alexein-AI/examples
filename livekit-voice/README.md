# LiveKit voice agent

A voice agent that remembers each caller. Tell it something in one call, such as where you are travelling, hang up,
call again, and ask: it knows. Before each reply it is given what the caller said in earlier calls, and every turn of this
call is saved for the next one.

## You need

- Python 3.10 to 3.14 and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- A [LiveKit Cloud](https://cloud.livekit.io) project: its URL, API key and secret. Speech and the model go through
  LiveKit's own inference, so no other keys are needed.

## Run it

```bash
cp .env.example .env        # then fill in the four values
uv run --env-file .env agent.py console
```

`console` talks to you through your computer's microphone and speakers. `dev` instead connects the agent to your
LiveKit project, where you can call it from the [Agents Playground](https://agents-playground.livekit.io) or your
own app.

```text
caller> Hi! I'm vegetarian, and I'm flying to Lisbon on Friday.
agent>  Great - would you like vegetarian restaurant recommendations in Lisbon, or help packing snacks for your flight?

(a new call)
caller> Any dinner ideas for my trip?
agent>  Try vegetarian petiscos in Lisbon: grilled vegetables, marinated olives, or a veggie caldo verde (ask them to
        skip the chouriço).
```

## How it works

[`agent.py`](agent.py) is LiveKit's voice agent with two lines added. `AlexeinMemory.from_job(...)` decides whose
memory the call reads: the id your backend puts in the dispatch's metadata as `alexein_user_id`, or else the
caller's LiveKit identity. `memory.attach(session)` saves every turn, and `AlexeinMemoryAgent` puts what the caller
said in earlier calls in front of the model before each reply. Memory never holds a reply up for more than a second
and a half.

## Learn more

- [LiveKit](https://docs.alexein.ai/integrations/livekit)
- [App users](https://docs.alexein.ai/concepts/app-users)
