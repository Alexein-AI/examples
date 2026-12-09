# Strands Agents

A Strands agent that remembers each user across conversations. Memory is recalled before the model answers and
the turn is saved after the agent replies. The agent also gets tools to search memory itself when recall did not
bring what it needs.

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

Each run is a new agent and a new conversation. The second one recalls what was said in the first:

```text
you> I work at Acme as a data engineer, and my manager is Priya.
assistant> Got it — you’re a data engineer at Acme and your manager is Priya. Would you like me to remember that for future conversations?

you> Who's my manager, and where do I work?
assistant> You work at Acme as a data engineer, and your manager is Priya. Want me to remember anything else or update that?
```

`APP_USER_ID` picks whose memory to use (default `strands-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) uses `alexein.strands`:

- `hooks=[memory]` searches the user's memory before each invocation and adds what it finds to the system prompt
  of the model calls in it, never to the conversation; after the agent replies, it saves the user's message and
  the answer.
- `tools=memory.tools()` gives the agent `memory_search` and `memory_open`.

Whose memory it is comes from `AlexeinHooks(user_id=...)`, set by your code. The tools take it from there, not
from their arguments, so the model cannot ask for anybody else's memory.

## Learn more

- [Strands Agents](https://docs.alexein.ai/integrations/strands)
- [App users](https://docs.alexein.ai/concepts/app-users)
