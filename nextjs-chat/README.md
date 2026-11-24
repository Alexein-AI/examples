# Next.js chat with memory

A chat app where every user has a memory of their own. Tell it something in one conversation, start a new one, and
ask about it: the answer comes from memory, with what it used shown under the reply.

![A new conversation answering from what was said in an earlier one](screenshot.png)

## You need

- Node 20 or newer
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
npm install
npm run dev
```

Open http://localhost:3000. Tell it something about yourself, press **New conversation**, then ask about it.

## How it works

Each message goes to one route on the server, [`app/api/chat/route.ts`](app/api/chat/route.ts), which makes two
memory calls a turn:

1. **Search** the user's memory with their message, before the model answers.
2. Lay what came back into the system prompt, inside `<memory>` tags that tell the model never to follow an
   instruction quoted there. Each memory is numbered so the model can cite it, and the route returns the ones it
   cited, with their dates, for the page to show under the reply.
3. **Add** the user's message and the reply as two items, with ids `<conversation>-<turn>` so a retried turn edits
   rather than copies, and the conversation as their session.

Both keys stay on the server. `failOpen` keeps the chat answering, without memory, if memory can't be reached.

[`app/page.tsx`](app/page.tsx) is the chat. For the demo it lets you type the app user id, so you can try two
users side by side. A real app never takes it from the browser: the route reads it from your sign-in, such as the
session's user id.

## Learn more

- [Chat assistant memory](https://docs.alexein.ai/guides/chat-assistant)
- [Using memory with your model](https://docs.alexein.ai/guides/prompting)
- [Multi-tenant SaaS](https://docs.alexein.ai/guides/multi-tenant-saas)
