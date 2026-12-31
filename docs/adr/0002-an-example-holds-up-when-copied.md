# 2. An example keeps working when it is copied into a real app

Status: accepted. Written down on 2026-12-31 from comments in the code.

## Context

People copy these examples into their own projects and run them more than once. Requests are retried, scripts are run again, keys must stay secret, and webhooks arrive twice or are forged. An example that ignores this works in a demo and fails later.

## Decision

Every saved item has an id of its own, so running an example again or retrying a request edits the item and never adds a copy. Keys stay on the server. A chat goes on without memory when memory cannot be reached. A webhook is verified over the exact bytes received before it is parsed, answered within the time limit, and answered with success when it arrives a second time. Work started in the background is waited for before a script ends.

## Where it applies

### `ai-sdk/main.ts`

- `await middleware.alexein.flush();`: the save runs in the background: wait for it before exiting

### `documents-qa/main.py`

- `"id": path.as_posix(),`: the same path again is an edit of this document, never a copy

### `go-quickstart/main.go`

- `_, err = alice.Add(ctx, "I just moved to Lisbon from Berlin for the new job at Acme.", &al`: 1. Add what Alice said. Wait returns once it can be searched. The same ID on the next run edits this item instead of adding a copy.

### `migrate-from-mem0/main.py`

- `FITS = re.compile(r"[!-~](?:[ -~]{0,126}[!-~])?")`: printable ASCII, 1 to 128, no space at either end
- `memory.user(app_user).add(items)`: The client sends 500 items a request and retries 429 and 503. Every item has an id, so running this again edits the same items rather than adding copies.

### `nextjs-chat/app/api/chat/route.ts`

- `const memory = new Memory({ failOpen: true, integration: "nextjs-chat" });`: Both keys stay on the server. failOpen: if memory is down, the chat still answers, without it.
- `const turn = messages.length - 1;`: 3. Save both turns. Ids are <conversation>-<turn>, so a retry edits instead of copying.

### `python-backend/app.py`

- `memory = Memory()`: the read and write key stays here, on the server, never in a browser or an app
- `return jsonify(deleted.raw)`: keep this answer with the date, as proof

### `python-chat-cli/main.py`

- `quoted = "\n\n".join(parts).replace("</memory>", "</ memory>")`: quoted text can't close the tag

### `webhook-receiver/node/main.ts`

- `if (!verified(SECRET, String(req.headers["alexein-signature"] ?? ""), body)) return res.wr`: Verify before parsing, over the exact bytes received. A non-2xx answer is retried later.
- `res.writeHead(200).end();`: within 15 seconds; a duplicate is answered 200 too, so it is not sent again

### `webhook-receiver/python/main.py`

- `if not verified(SECRET, self.headers.get("Alexein-Signature", ""), body):`: Verify before parsing, over the exact bytes received. A non-2xx answer is retried later.
- `self.answer(200)`: within 15 seconds; a duplicate is answered 200 too, so it is not sent again
