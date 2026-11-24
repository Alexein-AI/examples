// Give one app user a memory, ask it a question, then erase it.
import { Memory } from "@alexein/sdk";

const memory = new Memory(); // reads ALEXEIN_API_KEY
const alice = memory.user("quickstart-alice"); // your own id for one of your app users

// 1. Add what Alice said. wait: true returns once it can be searched.
await alice.add("I just moved to Lisbon from Berlin for the new job at Acme.", {
  id: "msg-001",
  session: "onboarding",
  role: "user",
  author: { name: "Alice Chen", self: true },
  wait: true,
});
console.log("Added one message for quickstart-alice.\n");

// 2. Ask about it. context() is the answer laid out for a prompt.
const result = await alice.search("Where does Alice live now?");
console.log(result.context());

// 3. Erase what was added, for good. The receipt says what went.
const receipt = await alice.forget({ items: ["msg-001"] });
console.log(`\nForgot ${receipt.erased.items} item(s). Complete: ${receipt.complete}`);
