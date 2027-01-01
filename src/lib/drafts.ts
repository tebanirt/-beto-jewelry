/** Gmail drafts mirrored every minute by the Google script (tools/app-lauren). */
export interface AppDraft {
  draft_id: string;
  message_id: string;
  to_email: string | null;
  to_name: string | null;
  subject: string | null;
  body: string | null;
  attachments: string[];
  client_id: string | null;
  /** Last time the draft was written or changed in Gmail. */
  written_at: string;
  status: "open" | "sending" | "sent" | "gone";
  snoozed_until: string | null;
  alerted_at: string | null;
  reminded_at: string | null;
  send_requested_by: string | null;
  send_claimed_at: string | null;
  send_error: string | null;
  closed_at: string | null;
}

/** Ryan's rule: a draft that waits more than 2 minutes sends an alert. */
export const ALERT_AFTER_MS = 2 * 60 * 1000;
/** Still there after 3 hours: one reminder, never more. */
export const REMIND_AFTER_MS = 3 * 60 * 60 * 1000;
/** Without news from the Google script for this long, the app says so. */
export const STALE_AFTER_MS = 10 * 60 * 1000;

const QUOTE = [
  /^\s*(le|on)\b.{0,200}(a écrit|wrote)\s*:\s*$/im,
  /^\s*(le|on)\b[^\n]{0,160}\n[^\n]{0,120}(a écrit|wrote)\s*:\s*$/im,
  /^-{2,}\s*(original message|message d'origine|forwarded message|message transféré)/im,
  /^\s*>/m,
];

/** The new text only: what the client already has in the thread is cut off. */
export function newText(body: string | null) {
  const text = (body ?? "").replace(/\r/g, "");
  const cut = QUOTE.reduce((min, re) => {
    const i = text.search(re);
    return i >= 0 && i < min ? i : min;
  }, text.length);
  return { text: text.slice(0, cut).replace(/\n{3,}/g, "\n\n").trim(), hasHistory: cut < text.length };
}

/** A price always needs Ryan's OK before it goes out. */
export const hasPrice = (body: string | null) => /\$\s?\d|\d[\d\s,.]*\$/.test(newText(body).text);

export const waiting = (d: AppDraft, now = new Date()) =>
  d.status === "open" && (!d.snoozed_until || Date.parse(d.snoozed_until) <= now.getTime());

export const recipient = (d: Pick<AppDraft, "to_name" | "to_email">) => d.to_name || d.to_email || "No recipient yet";
