# LangChain agents (Python)

A LangChain agent that remembers each user across conversations. One middleware recalls what memory holds before
the model answers, saves the turn after the run, and gives the agent tools to search memory itself.

## You need

- Python 3.11 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env main.py "I've just started learning the cello, and my teacher is called Marta."
uv run --env-file .env main.py "What instrument am I learning, and who teaches me?"
```

Each run is a new conversation. The second one recalls what was said in the first:

```text
you> I've just started learning the cello, and my teacher is called Marta.
assistant> Nice — congrats on starting the cello, and Marta sounds like a great teacher. [...]

you> What instrument am I learning, and who teaches me?
assistant> You're learning the cello, and your teacher is Marta.
```

`APP_USER_ID` picks whose memory to use (default `langchain-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) gives `create_agent` one middleware from `alexein.langchain`:

- Before the agent starts, `AlexeinMiddleware` searches the user's memory with their latest message and adds what
  it finds to the system prompt of each model call in the run. It never goes into the messages, so it is not
  saved in your history.
- After the run, it saves the user's message and the final answer, in the session the run's `thread_id` names.
- It gives the agent `memory_search` and `memory_open`, for when recall did not bring what it needs.

Whose memory it is comes from the run's `context={"user_id": ...}`, set by your code, never by the model.

## Learn more

- [LangChain agents](https://docs.alexein.ai/integrations/langchain)
- [App users](https://docs.alexein.ai/concepts/app-users)
