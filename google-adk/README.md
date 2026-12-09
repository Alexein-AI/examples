# Google ADK

A Google Agent Development Kit agent that remembers each user across conversations. Memory is recalled before the
model answers and the turn is saved once the agent has answered. The agent also gets tools to search memory itself
when recall did not bring what it needs.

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
assistant> Thanks — noted that you work at Acme as a data engineer and your manager is Priya. Would you like me to remember that for future conversations?

you> Who's my manager, and where do I work?
assistant> Your manager is Priya, and you work at Acme as a data engineer.
```

`APP_USER_ID` picks whose memory to use (default `google-adk-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`). Any model name ADK knows works too.

## How it works

[`main.py`](main.py) uses `alexein.google_adk`:

- `AlexeinMemoryService()` is ADK's memory service, kept in Alexein. The `Runner` gets it as `memory_service`, so
  ADK's own `load_memory` and `preload_memory` tools would read the same memory.
- `before_model_callback=memory.recall` searches the user's memory once a turn and adds what it finds to the
  agent's instructions.
- `after_agent_callback=memory.remember` saves the user's message and the agent's reply.
- `memory.tools()` gives the agent `memory_search` and `memory_open`.

Whose memory it is comes from the `user_id` your code runs the session with. The model never sees it and cannot
ask for anybody else's memory.

## Learn more

- [Google ADK](https://docs.alexein.ai/integrations/google-adk)
- [App users](https://docs.alexein.ai/concepts/app-users)
