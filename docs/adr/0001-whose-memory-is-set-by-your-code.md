# 1. Whose memory is used is set by your code, never by the model

Status: accepted. Written down on 2026-12-31 from comments in the code.

## Context

Each of your users has a memory of their own. A model decides what to say and which tools to call, and text it reads can try to steer it. If a user's id were something the model could fill in, it could be talked into opening another person's memory.

## Decision

Every example takes the user's id from your own code: a constant in the small ones, the run's context in the framework ones, and your sign-in in an app with pages. No tool shown to the model takes a user id. The demo apps that let you choose a user say that a real app takes it from its sign-in on the server. Letting the model pass the id was turned down in every example, even where a framework makes it easy.

## Where it applies

### `agno/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "agno-user")`: whose memory: set by your code, never the model

### `ai-sdk/main.ts`

- `const userId = process.env.APP_USER_ID ?? "ai-sdk-user";`: Whose memory is read is decided by your code: the userId you pass, never the model.

### `crewai/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "crewai-user")`: whose memory: set by your code, never the model

### `google-adk/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "google-adk-user")`: whose memory: set by your code, never the model

### `langchain/python/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "langchain-user")`: whose memory: set by your code, never the model

### `langchain/typescript/main.ts`

- `const userId = process.env.APP_USER_ID ?? "langchain-user";`: Whose memory is read is decided by your code: the run's context, never the model.

### `langgraph/python/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "langgraph-user")`: whose memory: set by your code, never the model

### `langgraph/typescript/main.ts`

- `const context = { user_id: process.env.APP_USER_ID ?? "langgraph-user" };`: Whose memory is read is decided by your code: the run's context, never the model.

### `livekit-voice/agent.py`

- `memory = AlexeinMemory.from_job(ctx, metadata_key="alexein_user_id")`: Your own id for the caller, which your backend puts in the dispatch's metadata.

### `llama-index/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "llama-index-user")`: whose memory: set by your code, never the model

### `mastra/main.ts`

- `const userId = process.env.APP_USER_ID ?? "mastra-user";`: Whose memory is read is decided by your code: the run's resource, never the model. Each run is a new conversation.

### `microsoft-agent-framework/python/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "agent-framework-user")`: whose memory: set by your code, never the model

### `nextjs-chat/app/api/chat/route.ts`

- `const user = memory.user(userId);`: In a real app the user id comes from your sign-in, never from the browser.

### `nextjs-chat/app/page.tsx`

- `const [userId, setUserId] = useState("nextjs-demo-user");`: The demo lets you pick the app user. A real app takes it from its sign-in, on the server.

### `openai-agents/python/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "openai-agents-user")`: whose memory: set by your code, never the model

### `openai-agents/typescript/main.ts`

- `const userId = process.env.APP_USER_ID ?? "openai-agents-user";`: Whose memory is read is decided by your code: the run's context, never the model.

### `openai-tools/python/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "openai-tools-user")`: set by your code, never by the model
- `if name == "memory_search":`: The tools take no user: whose memory is fixed above, so the model cannot reach anyone else's.

### `openai-tools/typescript/main.ts`

- `const user = new Memory().user(process.env.APP_USER_ID ?? "openai-tools-user");`: Whose memory the tools reach is fixed here, by your code. No tool takes a user id.

### `pydantic-ai/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "pydantic-ai-user")`: whose memory: set by your code, never the model

### `python-backend/app.py`

- `SESSIONS = {"demo-token-alice": "backend-demo-alice", "demo-token-bob": "backend-demo-bob"`: Replace with your auth. Two demo sign-in tokens stand in for your sessions here.

### `strands/main.py`

- `USER_ID = os.environ.get("APP_USER_ID", "strands-user")`: whose memory: set by your code, never the model
