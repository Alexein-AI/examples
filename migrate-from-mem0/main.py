"""Import a Mem0 export into Alexein, one app user per Mem0 user, then check it arrived.

    uv run --env-file .env main.py import sample-export.json
    uv run --env-file .env main.py check sample-export.json
"""

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict

from alexein import Memory

FITS = re.compile(r"[!-~](?:[ -~]{0,126}[!-~])?")  # printable ASCII, 1 to 128, no space at either end


def app_user_for(user_id: str) -> str:
    """Mem0's user id as it is, or a stable digest of one that can't be an app user id."""
    if FITS.fullmatch(user_id):
        return user_id
    return "u_" + hashlib.sha256(user_id.encode("utf-8")).hexdigest()[:32]


def item_for(m: dict) -> dict:
    item = {"id": f"mem0-{m['id']}", "kind": "note", "text": m["memory"]}
    if m.get("created_at"):
        item["at"] = m["created_at"]
    if m.get("expiration_date"):
        item["expires"] = m["expiration_date"]
    if m.get("session_id") or m.get("run_id"):
        item["session"] = m.get("session_id") or m.get("run_id")
    about = [f"category:{c}" for c in m.get("categories") or []]
    if m.get("agent_id"):
        about.append(f"agent:{m['agent_id']}")
    if about:
        item["about"] = about[:20]
    item["metadata"] = {**(m.get("metadata") or {}), "source": "mem0", "mem0_id": m["id"]}
    return item


def read_export(path: str) -> dict[str, list[dict]]:
    """Each Mem0 user id with the items for their memories."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    memories = data["results"] if isinstance(data, dict) else data
    by_user = defaultdict(list)
    for m in memories:
        by_user[m["user_id"]].append(item_for(m))
    return by_user


def import_export(memory: Memory, path: str) -> None:
    print("mem0 user id\tapp user id\titems")
    for user_id, items in read_export(path).items():
        app_user = app_user_for(user_id)
        # The client sends 500 items a request and retries 429 and 503. Every item has an id,
        # so running this again edits the same items rather than adding copies.
        memory.user(app_user).add(items)
        print(f"{user_id}\t{app_user}\t{len(items)}")
    print("\nKeep this mapping: your app sends the app user id as X-Alexein-User from now on.")


def check(memory: Memory, path: str) -> None:
    for user_id, items in read_export(path).items():
        app_user = app_user_for(user_id)
        ids = [item["id"] for item in items]
        counts = Counter()
        for start in range(0, len(ids), 500):
            counts.update(s.status for s in memory.user(app_user).status(ids[start : start + 500]).items)
        print(f"{app_user}: " + ", ".join(f"{n} {status}" for status, n in sorted(counts.items())))
    print("\nstored: searchable. processed: facts learned from it too. unknown: not held, or already expired.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["import", "check"])
    parser.add_argument("export", help="a Mem0 export: a JSON list of memories, or {\"results\": [...]}")
    args = parser.parse_args()
    with Memory() as memory:
        (import_export if args.command == "import" else check)(memory, args.export)


if __name__ == "__main__":
    main()
