# Your own agent, over MCP

An agent you built for yourself, connected to your own Alexein memory: everything your connected apps and AI
assistants keep there. It talks to the hosted MCP server with a personal key, searches your memory before it answers
about you, and saves what you tell it.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- A personal key with read and write access, from [Personal memory › Personal keys](https://app.alexein.ai/memory/keys)
  (not a project key from the console)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env main.py "I take my coffee black, and my sister Lena lives in Tokyo."
uv run --env-file .env main.py "What do you remember about me?"
```

The agent decides which memory tools to call, and the example prints each call:

```text
you> I take my coffee black, and my sister Lena lives in Tokyo.
  [memory_search] {"query":"user coffee preference and sister Lena lives in Tokyo"}
  [memory_add] {"items":[{"text":"Takes coffee black.", ...},{"text":"Sister Lena lives in Tokyo.", ...}]}
assistant> Got it: I'll remember you take your coffee black and that your sister Lena lives in Tokyo.

you> What do you remember about me?
  [memory_search] {"query":"what do you remember about me?"}
  [memory_latest] {"k":10}
assistant> I remember you take your coffee black, and that your sister Lena lives in Tokyo.
```

`OPENAI_MODEL` changes the model (default `gpt-5-mini`).

## How it works

[`main.py`](main.py) connects the OpenAI Agents SDK to `https://api.alexein.ai/v1/mcp` over Streamable HTTP with two
headers: `Authorization: Bearer <your key>` and `X-Alexein-User: me`, which names your own memory. The server lists
its tools (`memory_search`, `memory_add` and the rest) and the SDK hands them to the model. The instructions tell the
model when to search and when to save, since many frameworks never show it the server's own guidance.

No tool takes an account, so the model cannot reach anybody else's memory: the key and its header decide whose it
is. Keep the key on your own computer or server.

Any other framework that speaks MCP over Streamable HTTP takes the same URL and headers.

## Learn more

- [Your own agent](https://docs.alexein.ai/mcp/custom-agent)
- [MCP tools](https://docs.alexein.ai/mcp/tools)
