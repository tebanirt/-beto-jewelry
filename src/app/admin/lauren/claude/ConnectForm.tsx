"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { ErrorLine, api, input, primaryBtn } from "../ui";

export default function ConnectForm() {
  const router = useRouter();
  const [token, setToken] = useState("");
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(false);
  const [error, setError] = useState<string | null>(null);

  return (
    <form
      className="space-y-3"
      onSubmit={async (e) => {
        e.preventDefault();
        setBusy(true);
        setError(null);
        const res = await api("/api/admin/workspace/assistant", "POST", { token });
        setBusy(false);
        if (!res.ok) return setError(res.data.error || "Not saved. Try again.");
        setToken("");
        setDone(true);
        router.refresh();
      }}
    >
      <label className="block text-sm text-beto-gray">
        Token
        <input type="password" autoComplete="off" spellCheck={false} className={`${input} mt-1`} value={token} onChange={(e) => { setToken(e.target.value); setDone(false); }} required />
      </label>
      <button type="submit" disabled={busy} className={`${primaryBtn} w-full`}>{busy ? "Trying it…" : "Connect"}</button>
      {done && <p role="status" className="text-sm text-beto-black">Connected. &quot;Ask Claude&quot; now works in every client&apos;s file.</p>}
      <ErrorLine error={error} />
    </form>
  );
}
