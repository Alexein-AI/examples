# OpenAI Agents SDK (TypeScript)

An OpenAI Agents SDK chat that remembers you across conversations. Before each model call it adds what memory holds
for your message to the agent's instructions, and after each run it saves your message and the answer.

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

> I'm Lena. My daughter Mia turns seven on 3 February and she loves dinosaurs.
Nice to meet you, Lena — happy early birthday to Mia! I can help with dinosaur-themed party plans, gifts, cake…

> /new
(new conversation: only memory carries over)

> What does my daughter Mia love, and when does she turn seven?
Mia loves dinosaurs, and she turns seven on 3 February.
```

Long replies are cut short here (…).

`/new` starts a new conversation, so the second answer can only come from memory.

## How it works

[`main.ts`](main.ts) uses `AlexeinMemory` from `@alexein/sdk/openai-agents`. `memory.recall` is the run's
`callModelInputFilter`, so what it finds goes into the instructions and never into your conversation history.
`memory.remember(result)` saves the turn. `memory.tools()` also gives the agent `memory_search` and `memory_open`,
for when it wants to look further. Whose memory is read comes from the run's `context.userId`, set by the code
(`APP_USER_ID`, default `openai-agents-user`), never by the model.

## Learn more

- [OpenAI Agents SDK](https://docs.alexein.ai/integrations/openai-agents)
- [TypeScript SDK](https://docs.alexein.ai/sdks/typescript)
