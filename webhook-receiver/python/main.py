"""Receive Alexein webhooks: verify the signature, answer at once, skip duplicates, then do the work."""

import hashlib
import hmac
import json
import logging
import os
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SECRET = os.environ["ALEXEIN_WEBHOOK_SECRET"]
PORT = int(os.environ.get("PORT", "8000"))
PATH = "/hooks/alexein"

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.info

seen: set[str] = set()
seen_lock = threading.Lock()


def verified(secret: str, header: str, body: bytes, tolerance: int = 300) -> bool:
    parts = dict(p.split("=", 1) for p in header.split(",") if "=" in p)
    t, v1 = parts.get("t", ""), parts.get("v1", "")
    if not t.isdigit() or abs(time.time() - int(t)) > tolerance:
        return False
    expected = hmac.new(bytes(secret, "utf-8"), bytes(f"{t}.", "utf-8") + body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, v1)


def handle(event: dict) -> None:
    """The work, done after the answer. Events carry ids and counts, never an item's words."""
    kind, user, data = event["type"], event["end_user"], event["data"]
    if kind == "item.landed":
        log(f"{kind}: {len(data['items'])} item(s) stored for {user}")
    elif kind == "item.read":
        log(f"{kind}: {sum(i['facts'] for i in data['items'])} fact(s) learned for {user}")
    elif kind == "item.expired":
        log(f"{kind}: {len(data['items'])} item(s) expired for {user}")
    elif kind == "memory.updated":
        log(f"{kind}: {', '.join(data['fields']) or 'no fields'} changed for {user}")
    elif kind == "erasure.completed":
        log(f"{kind}: {data['erased']['items']} item(s) erased for {user}")
    elif kind == "end_user.deleted":
        log(f"{kind}: {user}")
    else:
        log(f"{kind}: {json.dumps(data)}")


class Receiver(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        if self.path != PATH:
            return self.answer(404)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if not verified(SECRET, self.headers.get("Alexein-Signature", ""), body):
            return self.answer(400)
        event = json.loads(body)
        with seen_lock:
            duplicate = event["id"] in seen
            seen.add(event["id"])
        self.answer(200)
        if duplicate:
            log(f"{event['type']}: {event['id']} seen already, skipped")
        else:
            handle(event)

    def answer(self, status: int) -> None:
        self.send_response(status)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *args: object) -> None:
        pass


log(f"Listening on http://localhost:{PORT}{PATH}")
ThreadingHTTPServer(("", PORT), Receiver).serve_forever()
