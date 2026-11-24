"""Give one app user a memory, ask it a question, then erase it."""

from alexein import Memory

memory = Memory()  # reads ALEXEIN_API_KEY
alice = memory.user("quickstart-alice")  # your own id for one of your app users

# 1. Add what Alice said. wait=True returns once it can be searched.
alice.add(
    "I just moved to Lisbon from Berlin for the new job at Acme.",
    id="msg-001",
    session="onboarding",
    role="user",
    author={"name": "Alice Chen", "self": True},
    wait=True,
)
print("Added one message for quickstart-alice.\n")

# 2. Ask about it. context() is the answer laid out for a prompt.
result = alice.search("Where does Alice live now?")
print(result.context())

# 3. Erase what was added, for good. The receipt says what went.
receipt = alice.forget(items=["msg-001"])
print(f"\nForgot {receipt.erased.items} item(s). Complete: {receipt.complete}")
