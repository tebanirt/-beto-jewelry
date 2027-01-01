/**
 * Client notes are one long text in the CRM: one dated line per event,
 * written by the agents, Rayane or Lauren, in French or English. This turns
 * them into a clean history, newest first.
 */

export type EntryKind = "reply" | "sent" | "draft" | "meeting" | "money" | "ring" | "form" | "note";
export type Entry = { date: string | null; time: string | null; by: string | null; text: string; kind: EntryKind };

const MONTHS: Record<string, string> = {
  janv: "01", févr: "02", fév: "02", mars: "03", avr: "04", mai: "05", juin: "06",
  juil: "07", août: "08", sept: "09", oct: "10", nov: "11", déc: "12",
};

const BRACKET = /^\[(\d{4}-\d{2}-\d{2})\s*([^\]]*)\]\s*(.*)$/;
const PLAIN = /^(\d{4}-\d{2}-\d{2})((?:\s+\d{1,2}\s*h(?:\s*\d{2})?)?)\s*(?:\(([^)]{1,60})\))?\s*[—–:-]?\s*(.*)$/;
const FRENCH = /^(\d{1,2})(?:er)?\s+(janv|févr|fév|mars|avr|mai|juin|juil|août|sept|oct|nov|déc)[a-zéû]*\.?\s+(\d{4})\s*(?:\(([^)]{1,60})\))?\s*[—–:-]?\s*(.*)$/i;

function kindOf(text: string): EntryKind {
  if (/\bcliente?s? a (répondu|écrit|accepté|choisi|confirmé|approuvé|dit)|(il|elle|a) (répond|répondu|écrit) :|client (replied|wrote|said)/i.test(text)) return "reply";
  if (/courriels? (est )?envoyé|courriel parti|texto envoyé|email sent|followed up|relance envoyée/i.test(text)) return "sent";
  if (/brouillon|pas envoyé|draft/i.test(text)) return "draft";
  if (/calendly|rendez-vous|rencontre|remise (fixée|confirmée|prévue)|consultation|meeting|pick-?up/i.test(text)) return "meeting";
  if (/paiement|payé|dépôt|virement|interac|solde|facture|soumission|\d\s?\$|\$\s?\d/i.test(text)) return "money";
  if (/pierre|coulée|fonte|casting|serti|design|gravure|rendu|grandeur|bague|production/i.test(text)) return "ring";
  return "note";
}

function meta(raw: string): { time: string | null; by: string | null } {
  const t = raw.match(/(\d{1,2})\s*h(?:\s*(\d{2}))?/);
  const by = raw.replace(t?.[0] ?? "", "").replace(/^[\s,;·-]+|[\s,;·-]+$/g, "");
  let time: string | null = null;
  if (t) {
    const h = Number(t[1]);
    time = `${h % 12 === 0 ? 12 : h % 12}:${t[2] ?? "00"} ${h < 12 ? "am" : "pm"}`;
  }
  return { time, by: by || null };
}

export function parseNotes(notes: string | null): Entry[] {
  const entries: Entry[] = [];
  for (const line of (notes ?? "").split("\n")) {
    const l = line.trim();
    if (!l) continue;
    let m = l.match(BRACKET);
    let date: string | null = null;
    let info = "";
    let text = l;
    if (m) {
      [, date, info, text] = m;
    } else if ((m = l.match(PLAIN))) {
      date = m[1];
      info = `${m[2] ?? ""} ${m[3] ?? ""}`;
      text = m[4];
    } else if ((m = l.match(FRENCH))) {
      date = `${m[3]}-${MONTHS[m[2].toLowerCase()]}-${m[1].padStart(2, "0")}`;
      info = m[4] ?? "";
      text = m[5];
    }
    if (!date) {
      const last = entries[entries.length - 1];
      // A line without a date continues the event above it.
      if (last) last.text += `\n${l}`;
      else entries.push({ date: null, time: null, by: null, text: l, kind: kindOf(l) });
      continue;
    }
    if (!text.trim()) continue;
    entries.push({ date, ...meta(info), text: text.charAt(0).toUpperCase() + text.slice(1), kind: kindOf(text) });
  }
  return entries
    .map((e, i) => ({ e, i }))
    .sort((a, b) => (b.e.date ?? "").localeCompare(a.e.date ?? "") || b.i - a.i)
    .map(({ e }) => e);
}
