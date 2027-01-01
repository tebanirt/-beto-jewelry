"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { ErrorLine, api } from "../../ui";
import { openGmailDrafts } from "../../gmail";

const big = "flex items-center justify-center w-full min-h-13 text-base font-medium transition-colors disabled:opacity-50";

export default function SendDraft({
  id, messageId, to, name, sending, leaving, error: lastError, price,
}: {
  id: string; messageId: string; to: string | null; name: string; sending: boolean; leaving: boolean; error: string | null; price: boolean;
}) {
  const router = useRouter();
  const [confirming, setConfirming] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // While it leaves, look every 5 s so "Sent" shows by itself.
  useEffect(() => {
    if (!sending) return;
    const t = setInterval(() => router.refresh(), 5000);
    return () => clearInterval(t);
  }, [sending, router]);

  async function act(body: object, after?: () => void) {
    setBusy(true);
    setError(null);
    const res = await api(`/api/admin/workspace/drafts/${encodeURIComponent(id)}`, "PATCH", body);
    setBusy(false);
    setConfirming(false);
    if (!res.ok) setError(res.data.error || "It did not work. Try again.");
    else after?.();
    router.refresh();
  }

  if (sending) {
    return (
      <div className="bg-beto-white border border-beto-gold p-4 space-y-3" aria-live="polite">
        <p className="text-base text-beto-black">Sending to {name}. It leaves within a minute.</p>
        {!leaving && (
          <button type="button" disabled={busy} className={`${big} border border-beto-black text-beto-black`} onClick={() => act({ action: "undo" })}>
            Stop, don&apos;t send
          </button>
        )}
        <ErrorLine error={error} />
      </div>
    );
  }

  return (
    <div className="space-y-2.5">
      {(error || lastError) && <p role="alert" className="text-sm text-red-700">{error || lastError}</p>}
      {price && <p className="text-sm text-beto-black">This email has a price in it. Send it only if Ryan said yes to that price.</p>}
      {confirming ? (
        <div className="bg-beto-white border border-beto-gold p-4 space-y-3">
          <p className="text-base text-beto-black">Send this to {name}?</p>
          <div className="grid grid-cols-2 gap-2">
            <button type="button" disabled={busy} className={`${big} border border-beto-gray-subtle text-beto-black`} onClick={() => setConfirming(false)}>Not yet</button>
            <button type="button" disabled={busy} className={`${big} bg-beto-black text-white`} onClick={() => act({ action: "send", messageId })}>{busy ? "One moment…" : "Yes, send"}</button>
          </div>
        </div>
      ) : (
        <button type="button" disabled={!to || busy} className={`${big} bg-beto-black text-white`} onClick={() => setConfirming(true)}>Send</button>
      )}
      <div className="grid grid-cols-2 gap-2">
        <button type="button" className={`${big} border border-beto-gray-subtle bg-beto-white text-beto-black !font-normal`} onClick={openGmailDrafts}>Change in Gmail</button>
        <button type="button" disabled={busy} className={`${big} border border-beto-gray-subtle bg-beto-white text-beto-black !font-normal`} onClick={() => act({ action: "later" }, () => router.push("/admin/lauren/drafts"))}>Tomorrow</button>
      </div>
    </div>
  );
}
