"""Answer a user's request to be forgotten: look, forget, keep the receipt, confirm.

    uv run --env-file .env main.py seed erasure-demo-alice
    uv run --env-file .env main.py look erasure-demo-alice --phrase "Rua das Flores"
    uv run --env-file .env main.py forget erasure-demo-alice --item address
    uv run --env-file .env main.py confirm erasure-demo-alice --item address --ask "Where does Alice live?"
    uv run --env-file .env main.py delete-user erasure-demo-alice
"""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from alexein import Memory, NotFoundError

RECEIPTS = Path("receipts")


def seed(user) -> None:
    """A few things to erase, so the other commands have something to work on."""
    user.add(
        [
            {"id": "address", "kind": "note", "text": "Alice lives at Rua das Flores 12, Lisbon."},
            {"id": "phone", "kind": "note", "text": "Alice's phone number is +351 912 345 678."},
            {"id": "chat-1-0001", "session": "chat-1", "role": "user", "text": "Can you move my delivery to Friday?"},
            {"id": "chat-1-0002", "session": "chat-1", "role": "assistant", "text": "Done, it now arrives on Friday."},
        ],
        author={"name": "Alice Chen", "self": True},
        wait=True,
    )
    print("Added 2 notes and a conversation (session chat-1).")


def look(user, phrase: str | None, question: str | None) -> None:
    """What memory holds: before the erasure, to find it, and after, to confirm it is gone."""
    if phrase:
        found = user.grep(phrase)
        print(f'grep "{phrase}": {found.total} found')
        for m in found.memories:
            print(f"  [{m.ref}] {one_line(m.text)}")
    if question:
        result = user.search(question)
        print(f'search "{question}": {len(result.memories)} found')
        for m in result.memories:
            print(f"  {m.type}: {one_line(m.text)}" + (f" [{m.ref}]" if hasattr(m, "ref") else ""))


def one_line(text: str) -> str:
    return " ".join(text.split())


def save_receipt(user_id: str, request: dict, answer: dict) -> Path:
    """Keep the answer whole, with the request, the date and the app user: your proof of what was removed."""
    RECEIPTS.mkdir(exist_ok=True)
    now = datetime.now(timezone.utc)
    path = RECEIPTS / f"{now:%Y%m%dT%H%M%SZ}-{user_id}.json"
    receipt = {"user": user_id, "date": now.isoformat(), "request": request, "answer": answer}
    path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return path


def forget(user, items: list[str], sessions: list[str], refs: list[str]) -> None:
    request = {"items": items, "sessions": sessions, "refs": refs}
    receipt = user.forget(items=items or None, sessions=sessions or None, refs=refs or None)
    e = receipt.erased
    print(f"Erased {e.items} item(s), {e.facts} fact(s), {e.versions} version(s).")
    if not receipt.complete:
        print("Some copies on their way in could not be checked yet: run the same forget again.")
    print("Receipt:", save_receipt(user.id, request, receipt.raw))


def confirm(user, items: list[str], phrase: str | None, question: str | None) -> None:
    for status in user.status(items).items if items else []:
        state = user.versions(status.id).state
        print(f"{status.id}: status {status.status}, versions say {state}")
    look(user, phrase, question)


def delete_user(user) -> None:
    deleted = user.delete()
    print(f"Deleted app user {deleted.user}: {deleted.deleted}")
    print("Receipt:", save_receipt(user.id, {"delete": True}, deleted.raw))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, text in [
        ("seed", "add sample memories to erase"),
        ("look", "find what to erase"),
        ("forget", "erase items, conversations or refs, and keep the receipt"),
        ("confirm", "check that it is gone"),
        ("delete-user", "erase the app user whole, and keep the receipt"),
    ]:
        command = commands.add_parser(name, help=text)
        command.add_argument("user", help="the app user id")
        if name in ("look", "confirm"):
            command.add_argument("--phrase", help="exact text to look for, such as an address")
        if name in ("look", "confirm"):
            command.add_argument("--ask", help="a question in plain words")
        if name in ("forget", "confirm"):
            command.add_argument("--item", action="append", default=[], help="an item id you gave at add")
        if name == "forget":
            command.add_argument("--session", action="append", default=[], help="a conversation's session id")
            command.add_argument("--ref", action="append", default=[], help="a ref that search or grep returned")
    args = parser.parse_args()

    user = Memory().user(args.user)
    try:
        if args.command == "seed":
            seed(user)
        elif args.command == "look":
            look(user, args.phrase, args.ask)
        elif args.command == "forget":
            forget(user, args.item, args.session, args.ref)
        elif args.command == "confirm":
            confirm(user, args.item, args.phrase, args.ask)
        else:
            delete_user(user)
    except NotFoundError:
        print(f"Memory holds nothing for {args.user}.")


if __name__ == "__main__":
    main()
