# Quickstart (TypeScript)

Give one of your app users a memory, ask it a question, and erase it: the three calls every app with memory makes.

## You need

- Node 20 or newer
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)

## Run it

```bash
cp .env.example .env        # then put your key in .env
npm install
npm start
```

```text
Added one message for quickstart-alice.

Where a value changed, the newest one is the answer - unless it was only a goal, an offer, or another thing of the same name.

- 2026-11-24: I just moved to Lisbon from Berlin for the new job at Acme.

Forgot 1 item(s). Complete: true
```

## How it works

[`main.ts`](main.ts) names an app user with `memory.user(...)`, using any id your app already has for them. The
first add creates their memory. `search` answers a question in plain words, and `context()` lays the answer out for a
prompt. `forget` erases what was added, for good, and returns a receipt.

## Learn more

- [Quickstart](https://docs.alexein.ai/quickstart)
- [TypeScript SDK](https://docs.alexein.ai/sdks/typescript)
