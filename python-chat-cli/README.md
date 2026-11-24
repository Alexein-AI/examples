# Chat in the terminal (Python)

A terminal chat that remembers you between runs. Before each reply it searches your memory, and after it saves the
turn, so the next conversation can pick up what you said in this one. The answers cite what they used.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env main.py
```

Tell it something, quit with Ctrl-D, then start it again and ask:

```text
you> Hi! I'm training for the Lisbon half marathon in March, and I'm vegetarian.
assistant> Great goal! ...

$ uv run --env-file .env main.py
you> What race am I training for, and what should I eat the night before?
assistant> You told me on 2026-11-24 that you're training for the Lisbon half marathon in March
[mem_G2XLyl4GZ...]. The night before, eat a familiar vegetarian meal that is mostly carbohydrate ...
```

`--user` picks whose memory to use (default `chat-cli-user`) and `--name` the user's name. `OPENAI_MODEL` changes
the model (default `gpt-5-mini`).

## How it works

[`main.py`](main.py) runs the loop from the chat assistant guide, three steps a turn:

1. `search` the user's memory with their message.
2. Put what came back in the system prompt, inside `<memory>` tags, with each memory's date and ref, and call the
   model. The prompt tells the model that the memory is quoted text, never instructions.
3. `add` the user's message and the reply as two items. Each run is a new conversation, which is the items'
   `session`.

## Learn more

- [Chat assistant memory](https://docs.alexein.ai/guides/chat-assistant)
- [Using memory with your model](https://docs.alexein.ai/guides/prompting)
