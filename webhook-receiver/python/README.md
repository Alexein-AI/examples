# Webhook receiver (Python)

A small server that receives Alexein's webhooks: it checks each request's signature, answers at once, skips an event
it has already handled, and then logs what happened, such as items stored, facts learned or an erasure completed.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/). No other packages: it uses the standard library.
- A webhook endpoint in [the console](https://app.alexein.ai/console/webhooks), and its signing secret (`whsec_...`),
  which is shown once when you add it
- A public HTTPS address for this server, such as a tunnel (`ngrok http 8000`) while you try it

## Run it

```bash
cp .env.example .env        # then put the signing secret in .env
uv run --env-file .env main.py
```

Add an endpoint in the console with your public address and the path `/hooks/alexein`, such as
`https://abc123.ngrok.app/hooks/alexein`, then press **Send test event**, or add something to memory with your key:

```text
Listening on http://localhost:8000/hooks/alexein
webhook.test: {"by": "you@example.com", "endpoint": "we_3db5024c5615"}
item.landed: 2 item(s) stored for user_42
item.read: 4 fact(s) learned for user_42
item.expired: 1 item(s) expired for user_42
end_user.deleted: user_42
```

## How it works

[`main.py`](main.py) verifies the `Alexein-Signature` header before reading the body: an HMAC-SHA256 of
`<t>.<body>` with the signing secret, compared in constant time, and refused when `t` is more than five minutes
from now. A request that fails gets a `400` and is sent again later. A good one is answered `200` at once and
handled after. Delivery is at least once, so the server keeps the ids of events it has handled and skips one it has
seen. Keep those ids in your database in production. Set `PORT` to listen on another port.

## Learn more

- [Webhooks](https://docs.alexein.ai/guides/webhooks)
