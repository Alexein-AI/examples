import { Memory } from "@alexein/sdk";

const memory = new Memory();
const alice = memory.user("quickstart-alice");

await alice.add("I just moved to Lisbon from Berlin for the new job at Acme.", {
  id: "msg-001",
  session: "onboarding",
  role: "user",
  author: { name: "Alice Chen", self: true },
  wait: true,
});
console.log("Added one message for quickstart-alice.\n");

const result = await alice.search("Where does Alice live now?");
console.log(result.context());

const receipt = await alice.forget({ items: ["msg-001"] });
console.log(`\nForgot ${receipt.erased.items} item(s). Complete: ${receipt.complete}`);
