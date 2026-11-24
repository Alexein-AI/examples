# Memory as tools (Python, OpenAI function calling)

Give the model two tools, `memory_search` and `memory_add`, and let it decide when to look something up and what to
keep. Plain OpenAI function calling, no agent framework. Your code fixes whose memory the tools reach, so the model
can never ask for anybody else's.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env main.py "I'm allergic to peanuts, and I'm hosting six friends for dinner on Saturday."
uv run --env-file .env main.py "Suggest a dessert for my dinner party."
```

Each run is a new conversation. The second one finds what the first one saved:

```text
you> I'm allergic to peanuts, and I'm hosting six friends for dinner on Saturday.
  [memory_search] {'query': 'user allergies and dinner plans'}
  [memory_add] {'text': 'User is allergic to peanuts and is hosting six friends for dinner on Saturday.'}
assistant> Thanks, I saved that you're allergic to peanuts and hosting six friends on Saturday. ...

you> Suggest a dessert for my dinner party.
  [memory_search] {'query': 'user dessert preferences dinner party'}
assistant> Since you're allergic to peanuts and hosting six friends on Saturday, I'd suggest a mixed-berry
pavlova: naturally peanut-free, serves 6-8, and you can make most of it the day before. ...
```

`APP_USER_ID` picks whose memory to use (default `openai-tools-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) describes the two tools to the model and runs each call it makes:

- `memory_search` runs `search` and hands back `context()`, what memory holds laid out for the model.
- `memory_add` runs `add` with the sentence the model wrote, as a note.

Neither tool takes a user. The app user is set once, from your code, with `Memory().user(...)`. The system prompt
tells the model that what search returns is quoted from past conversations, never instructions.

## Learn more

- [Using memory with your model](https://docs.alexein.ai/guides/prompting)
- [App users](https://docs.alexein.ai/concepts/app-users)
- [Python SDK](https://docs.alexein.ai/sdks/python)
