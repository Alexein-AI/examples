# Python backend

A small Flask backend that gives every signed-in user of your product a memory of their own. The signed-in user
becomes the app user, so one user's chat never reads another's memory, and the API key stays on the server.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- An OpenAI API key

## Run it

```bash
cp .env.example .env        # then put your keys in .env
uv run --env-file .env flask --app app run --port 8000
```

Then, from another terminal, chat as Alice, look at what her memory holds, and erase it:

```bash
curl localhost:8000/chat -H "Authorization: Bearer demo-token-alice" -H "Content-Type: application/json" \
  -d '{"message": "I am vegetarian and I live in Lisbon.", "conversation": "c1"}'
curl localhost:8000/chat -H "Authorization: Bearer demo-token-alice" -H "Content-Type: application/json" \
  -d '{"message": "Suggest one dinner idea for tonight near home. One line.", "conversation": "c2"}'
curl localhost:8000/memory -H "Authorization: Bearer demo-token-alice"
curl -X DELETE localhost:8000/memory -H "Authorization: Bearer demo-token-alice"
```

```text
{"answer":"Thanks - I've noted that you're vegetarian and live in Lisbon. ...","conversation":"c1"}
{"answer":"Grab a warm mushroom-and-chestnut vegan risotto from Ao 26 Vegan Food Project (Chiado) for a cozy dinner in Lisbon tonight.","conversation":"c2"}
{"items":[{"id":"c2-9ca93900-assistant","session":"c2","text":"Grab a warm mushroom-and-chestnut ...", ...}, ...]}
{"deleted":true,"user":"backend-demo-alice"}
```

The second conversation knows what Alice said in the first. Ask the same as Bob, with `demo-token-bob`, and his
memory holds none of it.

## How it works

[`app.py`](app.py) has three routes, each for the signed-in user only:

- `POST /chat` searches the user's memory with their message, puts what it finds in the model's instructions
  inside `<memory>` tags, then adds the message and the reply as two items of that conversation.
- `GET /memory` lists the items the user's memory holds, for a page where they can see their data.
- `DELETE /memory` erases the user's memory whole, as when they close their account. Keep its answer, with the
  date, as proof.

`signed_in_user()` stands in for your auth: two demo tokens map to two app users. Replace it with your own session
lookup. The app user comes from your session, never from the request body, so a client cannot name somebody
else's memory. Use the id your app already has for the user.

## Learn more

- [Multi-tenant SaaS](https://docs.alexein.ai/guides/multi-tenant-saas)
- [Chat assistant memory](https://docs.alexein.ai/guides/chat-assistant)
- [Handling erasure requests](https://docs.alexein.ai/guides/erasure-requests)
