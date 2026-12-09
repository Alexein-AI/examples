// A LangChain.js agent with long-term memory: one middleware recalls before the model and remembers after the run.
// Run it with a message; each run is a new conversation, and memory carries over.
import { alexeinMiddleware } from "@alexein/sdk/langchain";
import { ChatOpenAI } from "@langchain/openai";
import { createAgent } from "langchain";

const agent = createAgent({
  model: new ChatOpenAI({ model: process.env.OPENAI_MODEL ?? "gpt-5-mini" }),
  systemPrompt: "You are a helpful assistant. Keep replies short.",
  middleware: [alexeinMiddleware()], // reads ALEXEIN_API_KEY; recall, remember and the memory tools
});

// Whose memory is read is decided by your code: the run's context, never the model.
const userId = process.env.APP_USER_ID ?? "langchain-user";
const message = process.argv.slice(2).join(" ") || "What do you remember about me?";

const out = await agent.invoke(
  { messages: [{ role: "user", content: message }] },
  { context: { user_id: userId }, configurable: { thread_id: crypto.randomUUID() } },
);
console.log(`you> ${message}\nassistant> ${out.messages.at(-1)!.text}`);
