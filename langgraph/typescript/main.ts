import { AlexeinMemory, MemoryAnnotation, MemoryContext } from "@alexein/sdk/langgraph";
import { HumanMessage, SystemMessage } from "@langchain/core/messages";
import { END, MemorySaver, START, StateGraph } from "@langchain/langgraph";
import { ChatOpenAI } from "@langchain/openai";
import { createInterface } from "node:readline/promises";

const memory = new AlexeinMemory();
const model = new ChatOpenAI({ model: process.env.OPENAI_MODEL ?? "gpt-5-mini" });

async function agent(state: typeof MemoryAnnotation.State) {
  const system = "You are a helpful assistant. Keep replies short.\n\n" + memory.prompt(state);
  return { messages: [await model.invoke([new SystemMessage(system), ...state.messages])] };
}

const graph = new StateGraph(MemoryAnnotation, MemoryContext)
  .addNode("recall", memory.recall)
  .addNode("agent", agent)
  .addNode("remember", memory.remember)
  .addEdge(START, "recall")
  .addEdge("recall", "agent")
  .addEdge("agent", "remember")
  .addEdge("remember", END)
  .compile({ checkpointer: new MemorySaver() });

const context = { user_id: process.env.APP_USER_ID ?? "langgraph-user" };
let threadId = crypto.randomUUID();

const rl = createInterface({ input: process.stdin, output: process.stdout });
const prompt = () => process.stdout.write("> ");
console.log("Chat with memory. /new starts a fresh conversation, /exit quits.\n");
prompt();
for await (const line of rl) {
  const text = line.trim();
  if (text === "/exit") break;
  if (text === "/new") {
    threadId = crypto.randomUUID();
    console.log("(new conversation: only memory carries over)\n");
  } else if (text) {
    const state = await graph.invoke(
      { messages: [new HumanMessage(text)] },
      { context, configurable: { thread_id: threadId } },
    );
    console.log(`${state.messages.at(-1)!.text}\n`);
  }
  prompt();
}
rl.close();
