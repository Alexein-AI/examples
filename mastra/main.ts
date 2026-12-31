import { AlexeinMemory } from "@alexein/sdk/mastra";
import { Agent } from "@mastra/core/agent";
import { MASTRA_RESOURCE_ID_KEY, MASTRA_THREAD_ID_KEY, RequestContext } from "@mastra/core/request-context";

const memory = new AlexeinMemory();
const agent = new Agent({
  id: "assistant",
  name: "Assistant",
  instructions: "You are a helpful assistant. Keep replies short.",
  model: `openai/${process.env.OPENAI_MODEL ?? "gpt-5-mini"}`,
  inputProcessors: [memory],
  outputProcessors: [memory],
  tools: memory.tools(),
});

const userId = process.env.APP_USER_ID ?? "mastra-user";
const message = process.argv.slice(2).join(" ") || "What do you remember about me?";
const requestContext = new RequestContext([
  [MASTRA_RESOURCE_ID_KEY, userId],
  [MASTRA_THREAD_ID_KEY, crypto.randomUUID()],
]);

const result = await agent.generate(message, { requestContext });
console.log(result.text);
