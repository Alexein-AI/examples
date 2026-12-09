# Quickstart (Go)

Give one of your app users a memory and ask it a question: add what they said, search it, and print what memory
found, ready to paste into a prompt. No model is needed.

## You need

- Go 1.22 or newer
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)

## Run it

```bash
cp .env.example .env        # then put your key in .env
set -a; . ./.env; set +a    # load it into this shell
go run .
```

```text
Added one message for quickstart-alice.

Where a value changed, the newest one is the answer - unless it was only a goal, an offer, or another thing of the same name.

- 2026-11-24: I just moved to Lisbon from Berlin for the new job at Acme.
```

## How it works

[`main.go`](main.go) names an app user with `client.User(...)`, using any id your app already has for them. The
first add creates their memory; `Wait: true` returns once it can be searched. `Search` answers a question in
plain words, and `Context()` lays the answer out for a prompt. Run it again: the same `ID` edits the message
instead of adding a copy, and the search finds it as before.

What it adds stays in your project until you erase it, in the console or with `alice.Forget(ctx,
alexein.ForgetOptions{Items: []string{"msg-001"}})`.

## Learn more

- [Quickstart](https://docs.alexein.ai/quickstart)
- [Go SDK](https://docs.alexein.ai/sdks/go)
