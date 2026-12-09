# LangChain agents (TypeScript)

A LangChain.js agent that remembers each user across conversations. One middleware recalls what memory holds before
the model answers, saves the turn after the run, and gives the agent tools to search memory itself.

## You need

- Node 20 or newer
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
npm install
npm start -- "I've just started learning the cello, and my teacher is called Marta."
npm start -- "What instrument am I learning, and who teaches me?"
```

Each run is a new conversation. The second one recalls what was said in the first:

```text
you> I've just started learning the cello, and my teacher is called Marta.
assistant> Nice — congratulations! Want a quick beginner practice plan, a few warm-ups (posture, bow hold, long tones), or some easy pieces to work on? [...]

you> What instrument am I learning, and who teaches me?
assistant> You're learning the cello, and your teacher is Marta.
```

`APP_USER_ID` picks whose memory to use (default `langchain-user`), and `OPENAI_MODEL` the model (default
`gpt-5-mini`).

## How it works

[`main.ts`](main.ts) gives `createAgent` one middleware, `alexeinMiddleware()` from `@alexein/sdk/langchain`. Before
the agent starts it searches the user's memory with their message and adds what it finds to the system prompt of
each model call, never to the messages. After the run it saves the message and the answer, in the session the run's
`thread_id` names. It also gives the agent `memory_search` and `memory_open`. Whose memory is read comes from the
run's `context.user_id`, set by the code, never by the model.

## Learn more

- [LangChain agents](https://docs.alexein.ai/integrations/langchain)
- [TypeScript SDK](https://docs.alexein.ai/sdks/typescript)
