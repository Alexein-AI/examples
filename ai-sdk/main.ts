// A Vercel AI SDK call with long-term memory: the middleware reads memory before the model and saves
// the exchange after it, and the tools let the model look further when it wants to.
// Each run is a new conversation, so what carries from one run to the next is memory alone:
//   npm start -- "I'm Lena. My daughter Mia turns seven on 3 February and she loves dinosaurs."
//   npm start -- "What does my daughter Mia love, and when does she turn seven?"
import { openai } from "@ai-sdk/openai";
import { Memory } from "@alexein/sdk";
import { alexeinMiddleware, alexeinTools } from "@alexein/sdk/ai-sdk";
import { generateText, isStepCount, wrapLanguageModel } from "ai";

const memory = new Memory(); // reads ALEXEIN_API_KEY; one for the process

// Whose memory is read is decided by your code: the userId you pass, never the model.
const userId = process.env.APP_USER_ID ?? "ai-sdk-user";
const session = crypto.randomUUID();
const message = process.argv.slice(2).join(" ") || "What do you remember about me?";

const middleware = alexeinMiddleware(memory, { userId, session });
const { text } = await generateText({
  model: wrapLanguageModel({
    model: openai(process.env.OPENAI_MODEL ?? "gpt-5-mini"), // reads OPENAI_API_KEY
    middleware,
  }),
  system: "You are a helpful assistant. Keep replies short.",
  tools: alexeinTools(memory, { userId, session }), // memory_search and memory_open
  stopWhen: isStepCount(5),
  prompt: message,
});
await middleware.alexein.flush(); // the save runs in the background: wait for it before exiting
console.log(text);
