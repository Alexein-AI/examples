# Alexein examples

Small, complete projects that give an app or an agent long-term memory with [Alexein](https://alexein.ai). Each
folder stands alone: clone the repo, open a folder, add your key, and run it.

```bash
git clone https://github.com/Alexein-AI/examples.git
cd examples/quickstart/python
cp .env.example .env        # then add your key
uv run --env-file .env main.py
```

You need an Alexein API key from [the console](https://app.alexein.ai/console/keys). Most examples also call a model
and need an OpenAI key; set `OPENAI_MODEL` in `.env` to use a model other than `gpt-5-mini`.

## Start here

| Example | What it shows | Language |
| --- | --- | --- |
| [quickstart](quickstart) | Add, search and forget for one app user | Python, TypeScript |
| [nextjs-chat](nextjs-chat) | A chat app where each user has their own memory, with the sources of each answer shown under it | TypeScript |
| [python-chat-cli](python-chat-cli) | The chat loop in a terminal: search before each reply, save each turn after it | Python |
| [openai-tools](openai-tools) | The model decides when to search and what to save, with plain function calling | Python, TypeScript |

## Agent frameworks

| Example | What it shows | Language |
| --- | --- | --- |
| [langgraph](langgraph) | A graph that recalls before the model and remembers after it | Python, TypeScript |
| [openai-agents](openai-agents) | An OpenAI Agents SDK agent that knows what the user said in earlier runs | Python, TypeScript |
| [crewai](crewai) | A crew whose memory is the user's | Python |
| [livekit-voice](livekit-voice) | A voice agent that remembers what the caller said in earlier calls | Python |
| [n8n-workflow](n8n-workflow) | A workflow to import, with an AI Agent that has long-term memory | n8n |
| [mcp-own-agent](mcp-own-agent) | An agent you built, connected to your own memory over MCP with a personal key | Python |

## Building an app

| Example | What it shows | Language |
| --- | --- | --- |
| [python-backend](python-backend) | A Flask backend where each signed-in user gets a memory of their own: chat, see it, erase it | Python |
| [documents-qa](documents-qa) | Add a folder of documents, then ask questions and get answers with citations | Python |
| [facts-over-time](facts-over-time) | Values that change, their history, a correction, and something that expires | Python |
| [webhook-receiver](webhook-receiver) | Verify each signed event and handle retries | Python, Node |
| [erasure-request](erasure-request) | Look, forget, and keep the receipt, or erase a user whole | Python |
| [migrate-from-mem0](migrate-from-mem0) | Import a Mem0 export, one app user for each Mem0 user, and check it | Python |

## Running them

- **Python** examples use [uv](https://docs.astral.sh/uv/): `uv run --env-file .env <file>.py`. Python 3.10 or newer.
- **TypeScript** examples need Node 20 or newer: `npm install`, then `npm start` (or `npm run dev` for Next.js).
- Keys stay in `.env`, which git ignores. Keep the Alexein key on your server, never in a browser.

Each example names its app users with ids of its own, such as `chat-demo-user`. What it adds stays in your project
until you erase it, in the console or with the API.

## Learn more

- [Docs](https://docs.alexein.ai) and the [Examples page](https://docs.alexein.ai/examples)
- [Python and TypeScript SDKs](https://github.com/Alexein-AI/sdk)

MIT licensed.
