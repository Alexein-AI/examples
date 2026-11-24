# OpenAI tools (TypeScript)

A terminal chat where the model decides when to use memory. It gets two tools, `memory_search` and `memory_add`,
through plain OpenAI function calling: it saves what you tell it, and looks things up when you ask, even in a new
conversation.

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

> I am allergic to peanuts, and I am flying to Kyoto in April.
  · memory_search({"query":"user allergies, travel plans, peanuts, Kyoto, April"})
  · memory_add({"text":"Allergic to peanuts; flying to Kyoto in April."})
Thanks — noted. I've saved that you're allergic to peanuts and that you're flying to Kyoto in April.

> /new
(new conversation: only memory carries over)

> Suggest a snack for my flight to Kyoto.
  · memory_search({"query":"flight to Kyoto snack"})
Noted you're allergic to peanuts. Quick snack pack that works well on a flight to Kyoto:

- 1–2 onigiri (rice balls) or a sandwich
- Seaweed snacks or rice crackers (check labels for peanut warnings)
…
```

Long replies are cut short here (…).

`· memory_add(...)` lines show the model calling a tool. `/new` drops the conversation, so the second answer can
only come from memory.

## How it works

[`main.ts`](main.ts) describes the two tools to the model, then runs each call it makes against
`@alexein/sdk`: `memory_search` is `user.search(query)`, whose `context()` goes back to the model, and `memory_add`
is `user.add(text)`, saved as a note in the user's words. Whose memory the tools reach is fixed in the code
(`APP_USER_ID`, default `openai-tools-user`). No tool takes a user id, so the model can't reach anyone else's
memory.

## Learn more

- [Using memory with your model](https://docs.alexein.ai/guides/prompting)
- [TypeScript SDK](https://docs.alexein.ai/sdks/typescript)
