import { alexeinMiddleware } from "@alexein/sdk/langchain";
import { ChatOpenAI } from "@langchain/openai";
import { createAgent } from "langchain";

const agent = createAgent({
  model: new ChatOpenAI({ model: process.env.OPENAI_MODEL ?? "gpt-5-mini" }),
  systemPrompt: "You are a helpful assistant. Keep replies short.",
  middleware: [alexeinMiddleware()],
});

const userId = process.env.APP_USER_ID ?? "langchain-user";
const message = process.argv.slice(2).join(" ") || "What do you remember about me?";

const out = await agent.invoke(
  { messages: [{ role: "user", content: message }] },
  { context: { user_id: userId }, configurable: { thread_id: crypto.randomUUID() } },
);
console.log(`you> ${message}\nassistant> ${out.messages.at(-1)!.text}`);
