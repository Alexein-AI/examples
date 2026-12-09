# LlamaIndex

A LlamaIndex agent that remembers each user across conversations. A memory block in LlamaIndex's `Memory` recalls
what the user said before the model answers and saves the conversation, and the agent gets tools to search memory
itself when recall did not bring what it needs.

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
assistant> Thanks — noted. You’re a data engineer at Acme and your manager is Priya. Would you like me to remember this for future chats or use it now (for tailoring advice, drafts, etc.)?

you> Who's my manager, and where do I work?
assistant> Your manager is Priya, and you work at Acme. Would you like me to remember any other details or update this?
```

`APP_USER_ID` picks whose memory to use (default `llama-index-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.py`](main.py) uses `alexein.llama_index`:

- `Memory.from_defaults(memory_blocks=[AlexeinMemoryBlock(user_id=...)])` gives the agent the user's memory. Each
  time the agent reads its memory, what memory holds for the user's message goes into the system message, and the
  conversation's messages are saved: the run's when it ends.
- `block.tools()` gives the agent `memory_search` and `memory_open`; `block.tools(write=True)` adds `memory_add`.

Whose memory it is comes from the block's `user_id`, set by your code. Its tools are for that user only, so the
model cannot ask for anybody else's memory.

## Learn more

- [LlamaIndex](https://docs.alexein.ai/integrations/llama-index)
- [App users](https://docs.alexein.ai/concepts/app-users)
