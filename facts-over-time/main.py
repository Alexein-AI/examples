"""Values that change over time: every value kept and dated, a wrong fact taken back, and a note that expires.

    uv run --env-file .env main.py
"""

import time
from datetime import date, datetime, timedelta, timezone

from alexein import Memory

ALICE = {"name": "Alice Chen", "self": True}


def days_ago(n: int) -> str:
    return (date.today() - timedelta(days=n)).isoformat()


# Three things Alice said over two years, each in a conversation of its own, dated when she said it.
MOVES = [
    {"id": "move-1", "session": "chat-1", "at": days_ago(730), "text": "I live in Berlin now, I started at Initech this week."},
    {"id": "move-2", "session": "chat-2", "at": days_ago(300), "text": "I just moved to Lisbon for the new job at Acme."},
    {"id": "move-3", "session": "chat-3", "at": days_ago(45), "text": "We moved to Porto last month, the new flat is great."},
]  # fmt: skip


def step(title: str) -> None:
    print(f"\n== {title}\n")


def wait_until_processed(user, ids: list[str], timeout: float = 300) -> bool:
    """Facts are learned after an add, usually within minutes. status says when an item's are ready."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if all(s.status == "processed" for s in user.status(ids).items):
            return True
        time.sleep(5)
    return False


def main() -> None:
    memory = Memory()
    alice = memory.user("facts-demo-alice")

    step("1. Alice says where she lives, three times over two years")
    for move in MOVES:
        print(f"  {move['at']}  {move['text']}")
    alice.add([{**move, "role": "user"} for move in MOVES], author=ALICE, wait=True)
    print("\nSearchable now. Waiting for the facts to be learned (usually under a few minutes)...")
    if not wait_until_processed(alice, [m["id"] for m in MOVES]):
        print("Not all processed yet: search shows the words themselves until the facts are ready.")

    step("2. Search: every value as stated, dated, newest first")
    print(alice.search("Where does Alice live?").context())

    step("3. Alice's story: what memory learned about her, oldest first")
    for line in alice.subject("Alice Chen").raw.get("timeline", []):
        print(f"  {line['text']}")

    step('4. Correct: Alice says "I never worked at Initech, that was my sister"')
    wrong = [f for f in alice.iter_facts() if "Initech" in f.text]
    for fact in wrong:
        print(f"  Taking back: {fact.text}")
        alice.correct(fact.ref, replacement="Alice Chen never worked at Initech. Her sister did.")
    if not wrong:
        print("  No fact mentions Initech yet: run this again in a few minutes to see a correction.")
    print()
    print(alice.search("Where has Alice worked?").context())

    step("5. Expiry: a note that is true for half a minute")
    expires = datetime.now(timezone.utc) + timedelta(seconds=30)
    alice.add(
        "Alice is at a conference in Madrid today.",
        id="conference",
        kind="note",
        expires=expires.isoformat(timespec="seconds"),
        wait=True,
    )
    print(f"  Added, expiring at {expires:%H:%M:%S} UTC. Status: {alice.status(['conference']).items[0].status}")
    time.sleep(max(0.0, (expires - datetime.now(timezone.utc)).total_seconds()) + 5)
    print(f"  {datetime.now(timezone.utc):%H:%M:%S} UTC. Status: {alice.status(['conference']).items[0].status}, "
          f"versions say: {alice.versions('conference').state}")  # fmt: skip

    alice.delete()
    print("\nErased facts-demo-alice, so the next run starts fresh.")


if __name__ == "__main__":
    main()
