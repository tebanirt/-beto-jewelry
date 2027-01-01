"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Bell, Share, SquarePlus } from "lucide-react";
import { alertState, turnOffAlerts, turnOnAlerts, type AlertState } from "./alerts-client";
import { ErrorLine, ghostBtn, primaryBtn } from "./ui";

/** Turns phone alerts on. `compact` hides itself once they are on. */
export default function Alerts({ compact = false }: { compact?: boolean }) {
  const [state, setState] = useState<AlertState | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let live = true;
    alertState()
      .then((s) => live && setState(s))
      .catch(() => live && setState("unsupported"));
    return () => {
      live = false;
    };
  }, []);

  if (state === null || (compact && (state === "on" || state === "unsupported"))) return null;

  const turn = async (on: boolean) => {
    setBusy(true);
    setError(null);
    try {
      if (on) setError(await turnOnAlerts());
      else await turnOffAlerts();
      setState(await alertState());
    } catch {
      setError("It did not work. Close the app, open it again and retry.");
    }
    setBusy(false);
  };

  return (
    <section className="bg-beto-white border border-beto-gold p-4" aria-labelledby="alerts-h">
      <h2 id="alerts-h" className="flex items-center gap-2 text-base font-medium text-beto-black">
        <Bell size={19} strokeWidth={1.6} aria-hidden />
        {state === "on" ? "Alerts are on" : "Get an alert when a draft waits"}
      </h2>
      {state === "install" && (
        <>
          <p className="text-sm text-beto-gray mt-2">First, put the app on your Home Screen:</p>
          <ol className="text-sm text-beto-black mt-2 space-y-2">
            <li className="flex items-center gap-2"><Share size={18} strokeWidth={1.6} aria-hidden /> 1. Tap Share in Safari</li>
            <li className="flex items-center gap-2"><SquarePlus size={18} strokeWidth={1.6} aria-hidden /> 2. Tap Add to Home Screen, then Add</li>
            <li className="pl-6.5">3. Open Beto from your Home Screen and sign in</li>
          </ol>
        </>
      )}
      {state === "off" && (
        <>
          <p className="text-sm text-beto-gray mt-1">After 2 minutes, your phone tells you who it&apos;s for.</p>
          <button type="button" disabled={busy} className={`${primaryBtn} w-full mt-3`} onClick={() => turn(true)}>
            {busy ? "One moment…" : "Turn on alerts"}
          </button>
        </>
      )}
      {state === "on" && (
        <>
          <p className="text-sm text-beto-gray mt-1">Between 8 am and 9 pm. Drafts written at night wait for the morning.</p>
          <div className="flex gap-2 mt-3">
            <button type="button" disabled={busy} className={ghostBtn} onClick={() => turn(true)}>Send me a test</button>
            <button type="button" disabled={busy} className={ghostBtn} onClick={() => turn(false)}>Turn off</button>
          </div>
        </>
      )}
      {state === "blocked" && <p className="text-sm text-beto-gray mt-1">Your phone is blocking them. Open Settings, Notifications, Beto, and allow them.</p>}
      {state === "unsupported" && (
        <p className="text-sm text-beto-gray mt-1">
          This browser can&apos;t show alerts. Your <Link className="underline" href="/admin/lauren/drafts">drafts</Link> are always here.
        </p>
      )}
      <ErrorLine error={error} />
    </section>
  );
}
