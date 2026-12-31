import { createHmac, timingSafeEqual } from "node:crypto";
import { createServer } from "node:http";

const SECRET = process.env.ALEXEIN_WEBHOOK_SECRET!;
const PORT = Number(process.env.PORT ?? 8000);
const PATH = "/hooks/alexein";

const seen = new Set<string>();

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
    default:
      return JSON.stringify(data);
  }
}

createServer((req, res) => {
  if (req.method !== "POST" || req.url !== PATH) return res.writeHead(404).end();
  const chunks: Buffer[] = [];
  req.on("data", (chunk: Buffer) => chunks.push(chunk));
  req.on("end", () => {
    const body = Buffer.concat(chunks);
    if (!verified(SECRET, String(req.headers["alexein-signature"] ?? ""), body)) return res.writeHead(400).end();
    const event: AlexeinEvent = JSON.parse(body.toString("utf8"));
    const duplicate = seen.has(event.id);
    seen.add(event.id);
    res.writeHead(200).end();
    if (duplicate) console.log(`${event.type}: ${event.id} seen already, skipped`);
    else console.log(`${event.type}: ${describe(event)}`);
  });
}).listen(PORT, () => console.log(`Listening on http://localhost:${PORT}${PATH}`));
