"""Give one app user a memory, ask it a question, then erase it."""

from alexein import Memory

memory = Memory()
alice = memory.user("quickstart-alice")

alice.add(
    "I just moved to Lisbon from Berlin for the new job at Acme.",
    id="msg-001",
    session="onboarding",
    role="user",
    author={"name": "Alice Chen", "self": True},
    wait=True,
)
print("Added one message for quickstart-alice.\n")

result = alice.search("Where does Alice live now?")
print(result.context())

receipt = alice.forget(items=["msg-001"])
print(f"\nForgot {receipt.erased.items} item(s). Complete: {receipt.complete}")
