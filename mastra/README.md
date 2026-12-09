# Mastra

A Mastra agent that remembers you across conversations. Before the model, it adds what memory holds for your
message to the agent's system messages; after the turn, it saves your message and the answer.

## You need

- Node 22.13 or newer, as Mastra needs
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
npm install
npm start -- "I'm Lena. My daughter Mia turns seven on 3 February and she loves dinosaurs."
npm start -- "What does my daughter Mia love, and when does she turn seven?"
```

```text
Hi Lena — happy early to Mia! I can help plan a dinosaur-themed 7th birthday. [...]

Mia loves dinosaurs, and she turns seven on 3 February.
```

Each run is a new conversation, so the second answer can only come from memory. Set
`OPENAI_MODEL` in `.env` to use a model other than `gpt-5-mini`.

## How it works

[`main.ts`](main.ts) uses `AlexeinMemory` from `@alexein/sdk/mastra`, a Mastra processor. In the agent's
`inputProcessors`, it searches memory once a turn with your message and adds what it finds as a system message,
which is never saved with the conversation. In its `outputProcessors`, it saves your message and the answer once
the turn is done. `memory.tools()` also gives the agent `memory_search` and `memory_open`, for when it wants to
look further. Whose memory is read is the run's resource, `MASTRA_RESOURCE_ID_KEY` in the request context, set by
the code (`APP_USER_ID`, default `mastra-user`), never by the model.

## Learn more

- [Mastra](https://docs.alexein.ai/integrations/mastra)
- [TypeScript SDK](https://docs.alexein.ai/sdks/typescript)
