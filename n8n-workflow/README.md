# n8n: chat with long-term memory

An n8n workflow you can import: a chat endpoint whose AI Agent remembers each user. Send it a user id and a message,
and it searches that user's memory before it answers and saves what they tell it, across conversations and days.

```text
Webhook ──► AI Agent ─────────────────────────────────► Respond
              ├─ OpenAI Chat Model
              ├─ Simple Memory      the last 10 messages
              ├─ Search Memory      Alexein Tool, App User = body.user
              └─ Save to Memory     Alexein Tool, App User = body.user
```

## You need

- n8n 2.x that you run yourself, or n8n Cloud once the node shows there
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

1. In n8n, open **Settings > Community Nodes > Install** and install `@alexein/n8n-nodes-alexein`.
2. Choose **Workflows > Import from File** and pick [`chat-with-memory.json`](chat-with-memory.json).
3. Add an **Alexein API** credential (your key; Base URL `https://api.alexein.ai`) to **Search Memory** and
   **Save to Memory**, and an OpenAI credential to **OpenAI Chat Model**.
4. Activate the workflow, then call it. The agent saves what it is told:

```bash
curl -X POST https://your-n8n.example.com/webhook/chat-with-memory \
  -H "Content-Type: application/json" \
  -d '{"user": "n8n-demo-user", "message": "I am vegetarian and I live in Porto."}'
```

```json
{"reply": "Got it - you're vegetarian and you live in Porto. How can I help with that?"}
```

It finds what reached the same user's memory anywhere else too, such as a note your app added over the API:

```bash
curl https://api.alexein.ai/v2/memory/add \
  -H "Authorization: Bearer $ALEXEIN_API_KEY" -H "X-Alexein-User: n8n-demo-user" \
  -H "Content-Type: application/json" \
  -d '{"items": [{"kind": "note", "text": "My dentist appointment is on Thursday at 3pm."}]}'

curl -X POST https://your-n8n.example.com/webhook/chat-with-memory \
  -H "Content-Type: application/json" \
  -d '{"user": "n8n-demo-user", "message": "When is my dentist appointment?"}'
```

```json
{"reply": "Your dentist appointment is on Thursday, 26 November 2026 at 3:00 PM."}
```

## How it works

The **Webhook** takes `user` and `message`. Both memory tools take their **App User** from `user`, never from the
model, so the agent can only reach that person's memory. The model fills the search question and the fact to save
with `$fromAI()`. **Simple Memory** keeps the last few messages; Alexein keeps everything else. The webhook takes
whatever `user` it is sent, so call it from your own backend, which knows who is signed in, and protect it with the
Webhook node's **Header Auth**.

## Learn more

- [n8n](https://docs.alexein.ai/integrations/n8n)
- [App users](https://docs.alexein.ai/concepts/app-users)
