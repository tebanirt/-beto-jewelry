"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { TOO_LONG_MS, type AppRequest } from "@/lib/ask";
import { agoLabel } from "@/lib/making";
import { ErrorLine, api, primaryBtn } from "./ui";

const FOR_CLIENT = [
  { label: "Write a follow-up", ask: "Write a short follow-up email to this client and leave it in the drafts." },
  { label: "Reply to them", ask: "Write a reply to this client's last message and leave it in the drafts." },
  { label: "What did we promise?", ask: "What did we promise this client, and for when?" },
];
const FOR_DAY = [
  { label: "What is urgent?", ask: "What is the most urgent thing to do today, for which client, and why?" },
  { label: "Who is waiting for us?", ask: "Which clients are waiting for an answer from us?" },
];

export default function AskClaude({ clientId = null, items, ready, isOwner }: { clientId?: string | null; items: AppRequest[]; ready: boolean; isOwner: boolean }) {
  const router = useRouter();
  const [question, setQuestion] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [now, setNow] = useState(() => Date.now());
  const late = (r: AppRequest) => r.status === "waiting" && now - Date.parse(r.created_at) > TOO_LONG_MS;
  const waiting = items.some((r) => r.status === "waiting" && !late(r));
  const unseen = items.filter((r) => r.status !== "waiting" && !r.notified_at).map((r) => r.id).join();

  useEffect(() => {
    if (!waiting) return;
    const timer = setInterval(() => {
      setNow(Date.now());
      if (document.visibilityState === "visible") router.refresh();
    }, 5000);
    return () => clearInterval(timer);
  }, [waiting, router]);

  // Read on screen: the phone does not need to ring for it.
  useEffect(() => {
    if (!unseen) return;
    const seen = () => {
      if (document.visibilityState === "visible") unseen.split(",").forEach((id) => api("/api/admin/workspace/ask", "PATCH", { id }));
    };
    seen();
    document.addEventListener("visibilitychange", seen);
    return () => document.removeEventListener("visibilitychange", seen);
  }, [unseen]);

  async function ask(text: string) {
    setBusy(true);
    setError(null);
    const res = await api("/api/admin/workspace/ask", "POST", { clientId, question: text });
    setBusy(false);
    if (!res.ok) return setError(res.data.error || "Not sent. Try again.");
    setQuestion("");
    setNow(Date.now());
    router.refresh();
  }

  if (!ready) {
    return (
      <p className="bg-beto-white border border-beto-gray-subtle p-4 text-sm text-beto-gray">
        {isOwner ? <Link href="/admin/lauren/claude" className="underline underline-offset-4 text-beto-gold-dark">Connect Claude to answer here</Link> : "Coming soon: Ryan still has to connect Claude."}
      </p>
    );
  }

  return (
    <div className="bg-beto-white border border-beto-gray-subtle p-4 space-y-3">
      <form className="flex gap-2 items-end" onSubmit={(e) => { e.preventDefault(); if (question.trim()) ask(question); }}>
        <textarea
          rows={2}
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          aria-label="Your question for Claude"
          placeholder={clientId ? "Ask anything about this client, or ask for a draft" : "Ask anything about your clients"}
          maxLength={1500}
          className="flex-1 min-w-0 px-3 py-2.5 border border-beto-gray-subtle bg-beto-white text-base leading-snug text-beto-black placeholder:text-beto-gray-light focus:outline-none focus:border-beto-gold resize-none"
        />
        <button type="submit" disabled={busy || !question.trim()} className={primaryBtn}>Ask</button>
      </form>
      <div className="flex flex-wrap gap-2">
        {(clientId ? FOR_CLIENT : FOR_DAY).map((q) => (
          <button key={q.label} type="button" disabled={busy || waiting} onClick={() => ask(q.ask)} className="min-h-11 px-3.5 text-sm border border-beto-gray-subtle text-beto-black disabled:opacity-50">
            {q.label}
          </button>
        ))}
      </div>
      <ErrorLine error={error} />
      {items.length > 0 && (
        <ul className="border-t border-beto-gray-subtle divide-y divide-beto-gray-subtle" aria-live="polite">
          {items.map((r) => (
            <li key={r.id} className="py-3 last:pb-0">
              <p className="text-sm text-beto-gray-light">{r.question}</p>
              {r.status === "waiting" && !late(r) ? (
                <p className="text-base text-beto-gold-dark mt-1">Claude is reading everything. It can take a few minutes. You can leave: your phone will tell you.</p>
              ) : (
                <p className="text-base leading-relaxed text-beto-black whitespace-pre-line break-words mt-1">{late(r) ? "No answer came back. Ask again." : r.answer}</p>
              )}
              {r.done_at && <p className="text-sm text-beto-gray-light mt-1">{agoLabel(r.done_at, new Date(now))}</p>}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
