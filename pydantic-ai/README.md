# Pydantic AI

A Pydantic AI agent that remembers each user across conversations. One capability recalls what the user said
before the model answers, saves the turn after the run, and gives the agent tools to search memory itself when
recall did not bring what it needs.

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
assistant> Thanks — got it. You work at Acme as a data engineer and your manager is Priya. Would you like me to remember this for future conversations or add any other details (team, projects, preferences)?

you> Who's my manager, and where do I work?
assistant> Your manager is Priya, and you work at Acme as a data engineer. Would you like me to remember any additional details (team, projects, preferences)?
```

`APP_USER_ID` picks whose memory to use (default `pydantic-ai-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) uses `alexein.pydantic_ai`:

- `capabilities=[AlexeinMemory()]` gives the agent its memory. Before each run, what memory holds for the user's
  message goes to the model just before it; after the run, the message and the answer are saved.
- The same capability gives the agent `memory_search` and `memory_open`. `AlexeinMemory(write=True)` adds
  `memory_add`, to let the model save as well.

Whose memory it is comes from the run's `deps=MemoryDeps(user_id=...)`, set by your code. Pydantic AI never sends
the deps to the model, so the model cannot ask for anybody else's memory.

## Learn more

- [Pydantic AI](https://docs.alexein.ai/integrations/pydantic-ai)
- [App users](https://docs.alexein.ai/concepts/app-users)
