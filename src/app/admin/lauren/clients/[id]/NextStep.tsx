"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { OWNERS, dayLabel, inSentence, todayISO, type NextOwner } from "@/lib/making";
import { ErrorLine, api, ghostBtn, input, primaryBtn } from "../../ui";

export default function NextStep({ clientId, text, owner, due, careful, written }: { clientId: string; text: string; owner: NextOwner; due: string | null; careful: string | null; written: boolean }) {
  const router = useRouter();
  const [editing, setEditing] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [form, setForm] = useState({ nextStep: "", owner: "lauren" as NextOwner, dueOn: "", careful: careful ?? "" });
  const late = due !== null && due < todayISO();

  async function act(body: object, after: () => void) {
    setBusy(true);
    setError(null);
    const res = await api(`/api/admin/workspace/cards/${clientId}`, "PATCH", body);
    setBusy(false);
    if (!res.ok) return setError(res.data.error || "Not saved. Try again.");
    after();
    router.refresh();
  }
  const edit = (fill: boolean) => {
    setForm({ nextStep: fill && written ? text : "", owner: fill ? owner : "lauren", dueOn: fill ? due ?? "" : "", careful: careful ?? "" });
    setEditing(true);
  };

  if (editing) {
    return (
      <form
        className="bg-beto-white border border-beto-gold p-4 space-y-3"
        onSubmit={(e) => { e.preventDefault(); act({ action: "save", ...form }, () => setEditing(false)); }}
      >
        <label className="block text-sm text-beto-gray">
          What&apos;s next?
          <input className={`${input} mt-1`} value={form.nextStep} onChange={(e) => setForm({ ...form, nextStep: e.target.value })} placeholder="e.g. Ask for the engraving text" maxLength={300} required autoFocus />
        </label>
        <fieldset>
          <legend className="text-sm text-beto-gray mb-1">Who does it?</legend>
          <div className="grid grid-cols-4 gap-1.5">
            {OWNERS.map((o) => (
              <button key={o.value} type="button" aria-pressed={form.owner === o.value} onClick={() => setForm({ ...form, owner: o.value })}
                className={`min-h-11 text-sm border ${form.owner === o.value ? "bg-beto-black border-beto-black text-white" : "border-beto-gray-subtle text-beto-black"}`}>
                {o.short}
              </button>
            ))}
          </div>
        </fieldset>
        <label className="block text-sm text-beto-gray">
          By when? (optional)
          <input type="date" className={`${input} mt-1 min-h-12`} value={form.dueOn} onChange={(e) => setForm({ ...form, dueOn: e.target.value })} />
        </label>
        <label className="block text-sm text-beto-gray">
          Be careful with… (optional)
          <input className={`${input} mt-1`} value={form.careful} onChange={(e) => setForm({ ...form, careful: e.target.value })} placeholder="e.g. Surprise: never email" maxLength={300} />
        </label>
        <div className="flex gap-2">
          <button type="submit" disabled={busy} className={`${primaryBtn} flex-1`}>{busy ? "Saving…" : "Save"}</button>
          <button type="button" className={ghostBtn} onClick={() => setEditing(false)}>Cancel</button>
        </div>
        <ErrorLine error={error} />
      </form>
    );
  }

  return (
    <div className="bg-beto-white border border-beto-gold p-4">
      <p className="text-sm text-beto-gold-dark">
        Next step · {OWNERS.find((o) => o.value === owner)?.short}
        {due && <span className={late ? "text-red-700 font-medium" : ""}> · {late ? "was due" : "by"} {inSentence(dayLabel(due))}</span>}
      </p>
      <p className="text-lg leading-snug text-beto-black mt-1">{text}</p>
      <div className="flex gap-2 mt-3">
        {written && (
          <button type="button" disabled={busy} className={`${primaryBtn} flex-1`} onClick={() => act({ action: "done" }, () => edit(false))}>
            {busy ? "Saving…" : "Done"}
          </button>
        )}
        <button type="button" disabled={busy} className={`${ghostBtn} ${written ? "" : "flex-1"}`} onClick={() => edit(true)}>{written ? "Change" : "Write the next step"}</button>
      </div>
      <ErrorLine error={error} />
    </div>
  );
}
