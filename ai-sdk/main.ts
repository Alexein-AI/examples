import { openai } from "@ai-sdk/openai";
import { Memory } from "@alexein/sdk";
import { alexeinMiddleware, alexeinTools } from "@alexein/sdk/ai-sdk";
import { generateText, isStepCount, wrapLanguageModel } from "ai";

const memory = new Memory();

const userId = process.env.APP_USER_ID ?? "ai-sdk-user";
const session = crypto.randomUUID();
const message = process.argv.slice(2).join(" ") || "What do you remember about me?";

const middleware = alexeinMiddleware(memory, { userId, session });
const { text } = await generateText({
  model: wrapLanguageModel({
    model: openai(process.env.OPENAI_MODEL ?? "gpt-5-mini"),
    middleware,
  }),
  system: "You are a helpful assistant. Keep replies short.",
  tools: alexeinTools(memory, { userId, session }),
  stopWhen: isStepCount(5),
  prompt: message,
});
await middleware.alexein.flush();
console.log(text);
