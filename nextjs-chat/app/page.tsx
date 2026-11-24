"use client";

import { useEffect, useRef, useState } from "react";

type Source = { ref: string; text: string; date: string | null };
type Message = { role: "user" | "assistant"; content: string; sources?: Source[] };

const newConversation = () => `conv-${crypto.randomUUID().slice(0, 8)}`;

export default function Chat() {
  // The demo lets you pick the app user. A real app takes it from its sign-in, on the server.
  const [userId, setUserId] = useState("nextjs-demo-user");
  const [conversation, setConversation] = useState(newConversation);
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const end = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const saved = localStorage.getItem("userId");
    if (saved) setUserId(saved);
  }, []);
  useEffect(() => {
    end.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  function changeUser(id: string) {
    setUserId(id);
    localStorage.setItem("userId", id);
  }

  function restart() {
    setConversation(newConversation());
    setMessages([]);
  }

  async function send(event: React.FormEvent) {
    event.preventDefault();
    const text = input.trim();
    if (!text || busy) return;
    const next: Message[] = [...messages, { role: "user", content: text }];
    setMessages(next);
    setInput("");
    setBusy(true);
    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          userId,
          conversation,
          messages: next.map(({ role, content }) => ({ role, content })),
        }),
      });
      if (!response.ok) throw new Error(await response.text());
      const { reply, sources } = await response.json();
      setMessages([...next, { role: "assistant", content: reply, sources }]);
    } catch {
      setMessages([...next, { role: "assistant", content: "Something went wrong. Try again." }]);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main>
      <header>
        <h1>Chat with memory</h1>
        <label>
          App user
          <input value={userId} onChange={(e) => changeUser(e.target.value)} disabled={busy} />
        </label>
        <button type="button" onClick={restart} disabled={busy}>
          New conversation
        </button>
      </header>

      <section className="messages">
        {messages.length === 0 && (
          <p className="hint">
            Tell it something about yourself, then start a new conversation and ask about it.
          </p>
        )}
        {messages.map((m, i) => (
          <div key={i} className={`message ${m.role}`}>
            <p>{m.content}</p>
            {m.sources && m.sources.length > 0 && (
              <ul className="sources">
                <li>From memory</li>
                {m.sources.map((s) => (
                  <li key={s.ref}>
                    {s.date && <time>{s.date.slice(0, 10)}</time>} {s.text}
                  </li>
                ))}
              </ul>
            )}
          </div>
        ))}
        {busy && <div className="message assistant pending">Thinking…</div>}
        <div ref={end} />
      </section>

      <form onSubmit={send}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Message"
          autoFocus
        />
        <button disabled={busy || !input.trim()}>Send</button>
      </form>
    </main>
  );
}
