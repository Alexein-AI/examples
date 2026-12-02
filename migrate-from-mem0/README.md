# Migrate from Mem0

Import a Mem0 export into Alexein: each Mem0 user becomes an app user, and each memory becomes a note with its
date, session, categories and metadata. Then check that every item arrived. `sample-export.json` is a small
made-up export to try it with, so no Mem0 account is needed.

Moving a Mem0 Platform account? One command reads it and imports every user, with the same item ids as this
script, so you need no export file and the two never copy each other:

```bash
export MEM0_API_KEY=m0-... ALEXEIN_API_KEY=ax_...
npx @alexein/cli import mem0          # or: uvx alexein-cli import mem0
```

This example is for a file: an export, or `get_all` from Mem0's open-source library, which has no account to read.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)
- A Mem0 export: the memories from Mem0's list endpoint (`client.get_all` in its Python SDK), saved as one JSON
  file, either a list or the `{"results": [...]}` object the endpoint returns

## Run it

```bash
cp .env.example .env        # then put your key in .env
uv run --env-file .env main.py import sample-export.json
uv run --env-file .env main.py check sample-export.json
```

```text
mem0 user id	app user id	items
alice@example.com	alice@example.com	3
u_8812	u_8812	2
zoë.müller	u_41c284921ec166bdc026125bedbac53f	1

Keep this mapping: your app sends the app user id as X-Alexein-User from now on.

alice@example.com: 2 stored, 1 unknown
u_8812: 2 stored
u_41c284921ec166bdc026125bedbac53f: 1 stored
```

One of Alice's memories, a trip in May, came with an expiry date that has passed, so memory let it go at once: its
status is `unknown`.

## How it works

[`main.py`](main.py) maps each Mem0 memory onto an item as the migration guide does:

| Mem0 | Alexein |
| --- | --- |
| `memory` | a `note` |
| `user_id` | the app user, kept as it is, or a stable digest when it is not plain ASCII or is longer than 128 characters |
| `id` | the item id `mem0-<id>`: run the import again and it edits the same items, never copies them |
| `created_at` | `at` |
| `run_id` / `session_id` | `session` |
| `categories`, `agent_id` | `about` tags, such as `category:food` and `agent:support-bot` |
| `expiration_date` | `expires` |
| `metadata` | `metadata`, with `source` and `mem0_id` added |

The client sends up to 500 items a request and retries when asked to slow down. `check` asks `status` about every
item id: `stored` items are searchable, and `processed` ones have had facts learned from them too.

Mem0 exports differ between versions and plans, so check the field names in your file against `item_for` before
you import it.

## Learn more

- [Move from Mem0](https://docs.alexein.ai/guides/migrate-from-mem0)
- [Facts & timing](https://docs.alexein.ai/concepts/facts)
