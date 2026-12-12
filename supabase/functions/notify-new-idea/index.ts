// =============================================================
// notify-new-idea
// Schickt eine Mail, sobald eine neue Idee zur Freigabe eingeht.
// Ausgelöst von einem Supabase Database Webhook (INSERT auf projects).
//
// Benötigte Secrets (Supabase → Edge Functions → Secrets):
//   SMTP_HOST, SMTP_PORT (465), SMTP_USER, SMTP_PASS  – Postfach bei All-Inkl
//   NOTIFY_TO       – Empfänger der Benachrichtigung
//   WEBHOOK_SECRET  – frei gewähltes Geheimwort, muss im Webhook als Header stehen
// =============================================================
import { SMTPClient } from "https://deno.land/x/denomailer@1.6.0/mod.ts";

const env = (k: string) => Deno.env.get(k) ?? "";
const oneLine = (s: unknown, max = 120) => String(s ?? "").replace(/\s+/g, " ").trim().slice(0, max);

const CATEGORIES: Record<string, string> = {
  environment: "Umwelt & Natur",
  education: "Bildung & Lernen",
  health: "Gesundheit",
  community: "Zusammenleben",
  other: "Sonstiges",
};

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405 });

  // Nur der eigene Webhook darf diese Funktion auslösen
  const secret = env("WEBHOOK_SECRET");
  if (!secret || req.headers.get("x-webhook-secret") !== secret) {
    return new Response("Unauthorized", { status: 401 });
  }

  let payload: any;
  try { payload = await req.json(); } catch { return new Response("Bad request", { status: 400 }); }

  const r = payload?.record;
  if (payload?.type !== "INSERT" || payload?.table !== "projects" || r?.status !== "pending") {
    return new Response("ignored");
  }

  const text = [
    "Eine neue Idee wartet auf deine Freigabe.",
    "",
    `Titel: ${oneLine(r.title)}`,
    `Bereich: ${CATEGORIES[r.category] ?? oneLine(r.category, 40)}`,
    `Eingereicht von: ${oneLine(r.username, 40)}`,
    "",
    "Beschreibung (gekürzt):",
    String(r.description ?? "").slice(0, 600),
    "",
    "Freigeben oder ablehnen:",
    "https://goodvibes.mosaik-design.at/admin",
  ].join("\n");

  const client = new SMTPClient({
    connection: {
      hostname: env("SMTP_HOST"),
      port: Number(env("SMTP_PORT") || 465),
      tls: true,
      auth: { username: env("SMTP_USER"), password: env("SMTP_PASS") },
    },
  });

  try {
    await client.send({
      from: `GoodVibes <${env("SMTP_USER")}>`,
      to: env("NOTIFY_TO"),
      subject: `Neue Idee zur Freigabe: ${oneLine(r.title, 80)}`,
      content: text,
    });
  } catch (e) {
    console.error("Mail fehlgeschlagen:", e);
    return new Response("mail failed", { status: 500 });
  } finally {
    await client.close();
  }
  return new Response("ok");
});
