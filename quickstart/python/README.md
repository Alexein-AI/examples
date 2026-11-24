# Quickstart (Python)

Give one of your app users a memory, ask it a question, and erase it: the three calls every app with memory makes.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)

## Run it

```bash
cp .env.example .env        # then put your key in .env
uv run --env-file .env main.py
```

```text
Added one message for quickstart-alice.

Where a value changed, the newest one is the answer - unless it was only a goal, an offer, or another thing of the same name.

- 2026-11-24: I just moved to Lisbon from Berlin for the new job at Acme.

Forgot 1 item(s). Complete: True
```

## How it works

[`main.py`](main.py) names an app user with `memory.user(...)`, using any id your app already has for them. The
first add creates their memory. `search` answers a question in plain words, and `context()` lays the answer out for a
prompt. `forget` erases what was added, for good, and returns a receipt.

## Learn more

- [Quickstart](https://docs.alexein.ai/quickstart)
- [Python SDK](https://docs.alexein.ai/sdks/python)
