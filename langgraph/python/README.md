# LangGraph (Python)

A LangGraph agent that remembers each user across conversations. One node recalls what memory holds before the
model answers, and one saves the turn after it.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env main.py "I've just adopted a rescue greyhound called Biscuit."
uv run --env-file .env main.py "What's my dog's name, and what breed is he?"
```

Each run is a new conversation. The second one recalls what was said in the first:

```text
you> I've just adopted a rescue greyhound called Biscuit.
assistant> Congratulations, Biscuit is a lovely name! Greyhounds are gentle, affectionate dogs ...

you> What's my dog's name, and what breed is he?
assistant> Your dog's name is Biscuit, and he's a greyhound (a rescue greyhound).
```

`APP_USER_ID` picks whose memory to use (default `langgraph-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) builds a three-node graph from `alexein.langgraph`:

- `memory.recall` searches the user's memory with their latest message.
- `agent` puts `memory.prompt(state)`, what recall found, in the system prompt and calls the model.
- `memory.remember` saves the user's message and the reply, in the session the run's `thread_id` names.

Whose memory it is comes from the run's `context={"user_id": ...}`, set by your code, never by the model. To let the
model look things up itself instead, bind `memory.tools()` to it.

## Learn more

- [LangGraph](https://docs.alexein.ai/integrations/langgraph)
- [App users](https://docs.alexein.ai/concepts/app-users)
