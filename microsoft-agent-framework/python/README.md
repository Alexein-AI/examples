# Microsoft Agent Framework (Python)

A Microsoft Agent Framework agent that remembers each user across conversations. Memory is recalled before the
model answers and the turn is saved after the run. The agent also gets tools to search memory itself when recall
did not bring what it needs.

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
assistant> Thanks — noted: you work at Acme as a data engineer and your manager is Priya. [...]

you> Who's my manager, and where do I work?
assistant> You work at Acme as a data engineer, and your manager is Priya.
```

`APP_USER_ID` picks whose memory to use (default `agent-framework-user`), and `OPENAI_MODEL` the model
(default `gpt-5-mini`). The agent reaches the model through the framework's OpenAI chat client; any other chat
client of the framework works the same.

## How it works

[`main.py`](main.py) uses `alexein.agent_framework`:

- `AlexeinContextProvider(user_id=...)` in the agent's `context_providers` searches the user's memory before each
  run and adds what it finds to the run's instructions. After the run it saves the user's message and the answer.
- `memory.tools()` gives the agent `memory_search` and `memory_open`.

Whose memory it is comes from `user_id`, set by your code. The tools take the user from the provider, not from
their arguments, so the model cannot ask for anybody else's memory.

## Learn more

- [Microsoft Agent Framework](https://docs.alexein.ai/integrations/microsoft-agent-framework)
- [App users](https://docs.alexein.ai/concepts/app-users)
