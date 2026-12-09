# Vercel AI SDK

A `generateText` call that remembers you across conversations. The middleware adds what memory holds for your
message to the system prompt before the model, and saves your message and the answer after it. The tools let the
model look further when it wants to.

## You need

- Node 20 or newer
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
Nice to meet you, Lena — happy early birthday to Mia! I can help with dinosaur-themed ideas (party plans, games, cake, decorations, favors, invitations or gift suggestions). [...]

Mia loves dinosaurs, and she turns seven on February 3.
```

Each run is a new conversation, so the second answer can only come from memory. Set `OPENAI_MODEL` in `.env` to
use a model other than `gpt-5-mini`.

## How it works

[`main.ts`](main.ts) wraps the model with `alexeinMiddleware` from `@alexein/sdk/ai-sdk`: before each call, what
memory holds about your latest message goes into the system prompt; after it, your message and the answer are
saved in the background, and `middleware.alexein.flush()` waits for that before the program exits.
`alexeinTools` gives the model `memory_search` and `memory_open` as AI SDK tools. Whose memory is read is the
`userId` the code passes (`APP_USER_ID`, default `ai-sdk-user`), never anything the model says.

## Learn more

- [Vercel AI SDK](https://docs.alexein.ai/integrations/ai-sdk)
- [Automatic memory](https://docs.alexein.ai/guides/automatic-memory)
