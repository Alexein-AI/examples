# Erasure requests

Answer a user's request to be forgotten, such as under the GDPR right to erasure: find what to erase, erase every
copy, keep a receipt as proof, and confirm it is gone. Or erase an app user whole, as when they close their account.

## You need

- Python 3.10 or newer and [uv](https://docs.astral.sh/uv/)
- An Alexein API key with read and write access, from [the console](https://app.alexein.ai/console/keys)

## Run it

```bash
cp .env.example .env        # then put your key in .env
uv run --env-file .env main.py seed erasure-demo-alice
uv run --env-file .env main.py look erasure-demo-alice --ask "Where does Alice live?"
uv run --env-file .env main.py forget erasure-demo-alice --item address
uv run --env-file .env main.py confirm erasure-demo-alice --item address --phrase "Rua das Flores" --ask "Where does Alice live?"
uv run --env-file .env main.py delete-user erasure-demo-alice
```

```text
Added 2 notes and a conversation (session chat-1).
search "Where does Alice live?": 4 found
  known: Alice lives at Rua das Flores 12, Lisbon. [said 2026-11-24]
  excerpt: Alice lives at Rua das Flores 12, Lisbon. [mem_yJ9Ofzm7X4Mo-7TkWydMO17yuo2oiPck5Qg1ZmE93xcWjbLBqJoDWA]
  ...
Erased 1 item(s), 0 fact(s), 1 version(s).
Receipt: receipts/20261124T123427Z-erasure-demo-alice.json
address: status unknown, versions say forgotten
grep "Rua das Flores": 0 found
search "Where does Alice live?": 2 found
  ...
Deleted app user erasure-demo-alice: True
Receipt: receipts/20261124T123430Z-erasure-demo-alice.json
```

`seed` adds a few sample memories to erase. Leave it out to work on an app user of your own.

## How it works

[`main.py`](main.py) has one command for each step of the erasure guide:

- `look` finds what to erase: `grep` for an exact phrase the user named, such as an address, and `search` with a
  question in plain words. Each result has a ref.
- `forget` erases by `--item` (the ids you gave at add), `--session` (a whole conversation) or `--ref` (a fact or
  excerpt from `look`), in any mix. It saves the answer whole, with the request, the date and the app user, as a
  JSON receipt in `receipts/`. When the receipt says it is not `complete`, some copies still on their way in could
  not be checked: run the same command again.
- `confirm` checks it is gone: `status` answers `unknown`, `versions` answers `forgotten`, and `grep` and `search`
  no longer return it.
- `delete-user` erases everything held for the app user, and anything still on its way in, and keeps that receipt
  too.

This is what the API does, not legal advice about what a request requires of you. Copies in your own systems, and
text you sent to a model provider, are yours to erase.

## Learn more

- [Handling erasure requests](https://docs.alexein.ai/guides/erasure-requests)
- [Erasure & receipts](https://docs.alexein.ai/concepts/erasure)
