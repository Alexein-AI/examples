# OpenAI Agents SDK (Python)

An OpenAI Agents SDK agent that remembers each user across conversations. Memory is recalled before the model
answers and the turn is saved after the run. The agent also gets tools to search memory itself when recall did not
bring what it needs.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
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
assistant> Thanks: you work at Acme as a data engineer and your manager is Priya.

you> Who's my manager, and where do I work?
assistant> You work at Acme, and your manager is Priya.
```

`APP_USER_ID` picks whose memory to use (default `openai-agents-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) uses `alexein.openai_agents`:

- `RunConfig(call_model_input_filter=memory.recall)` searches the user's memory once a turn and adds what it finds
  to the agent's instructions.
- `memory.remember(result)` saves the user's message and the final answer after the run.
- `memory.tools()` gives the agent `memory_search` and `memory_open`.

Whose memory it is comes from the run's `MemoryContext(user_id=...)`, set by your code. The SDK never sends the
context to the model, so the model cannot ask for anybody else's memory.

## Learn more

- [OpenAI Agents SDK](https://docs.alexein.ai/integrations/openai-agents)
- [App users](https://docs.alexein.ai/concepts/app-users)
