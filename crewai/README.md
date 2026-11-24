# CrewAI

A CrewAI crew whose memory is the user's own, kept in Alexein. A travel planner recalls what the traveller said on
earlier trips before it plans, and what it plans is saved for the next one.

## You need

- Python 3.11 to 3.13 and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env main.py "Plan a weekend in Porto. I'm vegetarian and I hate early flights."
uv run --env-file .env main.py "Now plan me a weekend in Seville."
```

The second plan keeps to what the traveller said for the first:

```text
you> Now plan me a weekend in Seville.
planner> Fly Fri afternoon/evening to Seville and return Sun late-evening - no early flights.
Stay central (Santa Cruz/Arenal) to keep walking distances short.
Sat late breakfast at a veggie-friendly cafe, then visit the Real Alcazar and wander Barrio de Santa Cruz.
Lunch of vegetarian tapas; afternoon at Seville Cathedral and climb the Giralda ...
```

`APP_USER_ID` picks whose memory to use (default `crewai-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) gives the crew `AlexeinMemory()` as its memory. CrewAI then recalls the user's memory before
every task and saves what each task found after it. `before_kickoff_callbacks=[memory.whose]` takes the user from
the kickoff's `inputs["user_id"]`, which your code sets, so the model never chooses whose memory it reads.

## Learn more

- [CrewAI](https://docs.alexein.ai/integrations/crewai)
- [App users](https://docs.alexein.ai/concepts/app-users)
