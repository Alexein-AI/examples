# LangGraph (TypeScript)

A LangGraph.js chat that remembers you across conversations. The graph is `recall -> agent -> remember`: recall
finds what memory holds for your message, the agent answers with it in its system prompt, and remember saves the
turn.

## You need

- Node 20 or newer
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
npm install
npm start
```

```text
Chat with memory. /new starts a fresh conversation, /exit quits.

> I am learning Portuguese because I am moving to Porto in June.
Great — Porto is lovely. A few quick tips: focus on European Portuguese sounds, and learn survival phrases…

> /new
(new conversation: only memory carries over)

> Why am I learning Portuguese?
Because you told me you're moving to Porto in June — that's the main reason.
…
```

Long replies are cut short here (…).

`/new` starts a new conversation, so the second answer can only come from memory.

## How it works

[`main.ts`](main.ts) builds the graph with `AlexeinMemory` from `@alexein/sdk/langgraph`: its `recall` and
`remember` are nodes, and `memory.prompt(state)` is what recall found, ready for the system prompt. The checkpointer
keeps one conversation; memory is what outlives it. Whose memory is read comes from the run's `context.user_id`,
set by the code (`APP_USER_ID`, default `langgraph-user`), never by the model.

## Learn more

- [LangGraph](https://docs.alexein.ai/integrations/langgraph)
- [TypeScript SDK](https://docs.alexein.ai/sdks/typescript)
