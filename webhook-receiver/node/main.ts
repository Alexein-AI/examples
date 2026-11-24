// Receive Alexein webhooks: verify the signature, answer at once, skip duplicates, then do the work.
import { createHmac, timingSafeEqual } from "node:crypto";
import { createServer } from "node:http";

const SECRET = process.env.ALEXEIN_WEBHOOK_SECRET!; // the endpoint's signing secret, whsec_...
const PORT = Number(process.env.PORT ?? 8000);
const PATH = "/hooks/alexein";

const seen = new Set<string>(); // event ids handled; keep these in your database in production

type AlexeinEvent = {
  id: string;
  type: string;
  created: string;
  project: string;
  end_user: string | null;
  data: Record<string, any>;
};

export function verified(secret: string, header: string, body: Buffer, tolerance = 300): boolean {
  const parts = Object.fromEntries(header.split(",").map((p) => p.split("=", 2)));
  const t = Number(parts.t);
  if (!Number.isInteger(t) || Math.abs(Date.now() / 1000 - t) > tolerance) return false;
  const expected = createHmac("sha256", secret).update(`${t}.`).update(body).digest();
  const given = Buffer.from(parts.v1 ?? "", "hex");
  return given.length === expected.length && timingSafeEqual(given, expected);
}

// The work, done after the answer. Events carry ids and counts, never an item's words.
function describe({ type, end_user: user, data }: AlexeinEvent): string {
  switch (type) {
    case "item.landed":
      return `${data.items.length} item(s) stored for ${user}`;
    case "item.read":
      return `${data.items.reduce((n: number, i: { facts: number }) => n + i.facts, 0)} fact(s) learned for ${user}`;
    case "item.expired":
      return `${data.items.length} item(s) expired for ${user}`;
    case "memory.updated":
      return `${data.fields.join(", ") || "no fields"} changed for ${user}`;
    case "erasure.completed":
      return `${data.erased.items} item(s) erased for ${user}`;
    case "end_user.deleted":
      return `${user}`;
    default: // webhook.test, and any event added later
      return JSON.stringify(data);
  }
}

createServer((req, res) => {
  if (req.method !== "POST" || req.url !== PATH) return res.writeHead(404).end();
  const chunks: Buffer[] = [];
  req.on("data", (chunk: Buffer) => chunks.push(chunk));
  req.on("end", () => {
    const body = Buffer.concat(chunks);
    // Verify before parsing, over the exact bytes received. A non-2xx answer is retried later.
    if (!verified(SECRET, String(req.headers["alexein-signature"] ?? ""), body)) return res.writeHead(400).end();
    const event: AlexeinEvent = JSON.parse(body.toString("utf8"));
    const duplicate = seen.has(event.id);
    seen.add(event.id);
    res.writeHead(200).end(); // within 15 seconds; a duplicate is answered 200 too, so it is not sent again
    if (duplicate) console.log(`${event.type}: ${event.id} seen already, skipped`);
    else console.log(`${event.type}: ${describe(event)}`);
  });
}).listen(PORT, () => console.log(`Listening on http://localhost:${PORT}${PATH}`));
