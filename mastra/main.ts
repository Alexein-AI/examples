// A Mastra agent with long-term memory: recall before the model, remember after the turn.
// Each run is a new conversation, so what carries from one run to the next is memory alone:
//   npm start -- "I'm Lena. My daughter Mia turns seven on 3 February and she loves dinosaurs."
//   npm start -- "What does my daughter Mia love, and when does she turn seven?"
import { AlexeinMemory } from "@alexein/sdk/mastra";
import { Agent } from "@mastra/core/agent";
import { MASTRA_RESOURCE_ID_KEY, MASTRA_THREAD_ID_KEY, RequestContext } from "@mastra/core/request-context";

const memory = new AlexeinMemory(); // reads ALEXEIN_API_KEY
const agent = new Agent({
  id: "assistant",
  name: "Assistant",
  instructions: "You are a helpful assistant. Keep replies short.",
  model: `openai/${process.env.OPENAI_MODEL ?? "gpt-5-mini"}`, // reads OPENAI_API_KEY
  inputProcessors: [memory], // what memory holds for the message, before the model
  outputProcessors: [memory], // the message and the answer, saved after the turn
  tools: memory.tools(), // memory_search and memory_open, for when the model wants more
});

// Whose memory is read is decided by your code: the run's resource, never the model. Each run is a new conversation.
const userId = process.env.APP_USER_ID ?? "mastra-user";
const message = process.argv.slice(2).join(" ") || "What do you remember about me?";
const requestContext = new RequestContext([
  [MASTRA_RESOURCE_ID_KEY, userId],
  [MASTRA_THREAD_ID_KEY, crypto.randomUUID()],
]);

const result = await agent.generate(message, { requestContext });
console.log(result.text);
