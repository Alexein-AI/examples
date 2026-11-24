// An OpenAI Agents SDK chat with long-term memory: recall before each model call, remember after each run.
// Type a message; /new starts a fresh conversation (memory stays); /exit quits.
import { AlexeinMemory, type MemoryContext } from "@alexein/sdk/openai-agents";
import { Agent, run, user, type AgentInputItem } from "@openai/agents";
import { createInterface } from "node:readline/promises";

const memory = new AlexeinMemory(); // reads ALEXEIN_API_KEY
const agent = new Agent({
  name: "Assistant",
  instructions: "You are a helpful assistant. Keep replies short.",
  model: process.env.OPENAI_MODEL ?? "gpt-5-mini",
  tools: memory.tools(), // memory_search and memory_open, for when the model wants more
});

// Whose memory is read is decided by your code: the run's context, never the model.
const userId = process.env.APP_USER_ID ?? "openai-agents-user";
let context: MemoryContext = { userId, sessionId: crypto.randomUUID() };
let history: AgentInputItem[] = [];

const rl = createInterface({ input: process.stdin, output: process.stdout });
const prompt = () => process.stdout.write("> ");
console.log("Chat with memory. /new starts a fresh conversation, /exit quits.\n");
prompt();
for await (const line of rl) {
  const text = line.trim();
  if (text === "/exit") break;
  if (text === "/new") {
    context = { userId, sessionId: crypto.randomUUID() };
    history = [];
    console.log("(new conversation: only memory carries over)\n");
  } else if (text) {
    const result = await run(agent, [...history, user(text)], {
      context,
      callModelInputFilter: memory.recall, // what memory holds, added to this turn's instructions
    });
    await memory.remember(result); // the user's message and the answer
    history = result.history;
    console.log(`${result.finalOutput}\n`);
  }
  prompt();
}
rl.close();
