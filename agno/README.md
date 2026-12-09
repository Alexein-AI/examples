# Agno

An Agno agent that remembers each user across conversations. Memory is recalled before the model answers and the
turn is saved after the run. The agent also gets tools to search memory itself when recall did not bring what it
needs.

## You need

- Python 3.11 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env main.py "I work at Acme as a data engineer, and my manager is Priya."
uv run --env-file .env main.py "Who's my manager, and where do I work?"
```

Each run is a new conversation. The second one recalls what was said in the first:

```text
you> I work at Acme as a data engineer, and my manager is Priya.
assistant> Got it — you work at Acme as a data engineer and your manager is Priya. [...]

you> Who's my manager, and where do I work?
assistant> Your manager is Priya, and you work at Acme. Want me to save or update any of that info?
```

`APP_USER_ID` picks whose memory to use (default `agno-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) uses `alexein.agno`:

- `pre_hooks=[memory.recall]` searches the user's memory once a run, and
  `instructions=memory.instructions(...)` adds what it finds after your instructions, in that run's system
  message.
- `post_hooks=[memory.remember]` saves the user's message and the answer after the run.
- `tools=[memory.tools()]` gives the agent `memory_search` and `memory_open`.

Whose memory it is comes from the run's `user_id`, set by your code in `agent.run(..., user_id=...)`. The tools
take it from the run, not from their arguments, so the model cannot ask for anybody else's memory.

## Learn more

- [Agno](https://docs.alexein.ai/integrations/agno)
- [App users](https://docs.alexein.ai/concepts/app-users)
