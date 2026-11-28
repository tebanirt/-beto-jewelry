"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";

/** Boutons de réponse d'une décision : un choix proposé, une réponse libre, ou « plus nécessaire ». */
export default function DecisionControls({ id, options }: { id: string; options: string[] }) {
  const router = useRouter();
  const [saving, setSaving] = useState(false);
  const [other, setOther] = useState("");
  const [error, setError] = useState<string | null>(null);

  async function send(body: { reponse?: string; annuler?: boolean }) {
    setSaving(true);
    setError(null);
    try {
      const res = await fetch(`/api/admin/decisions/${id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      if (!res.ok) {
        const data = (await res.json().catch(() => null)) as { error?: string } | null;
        throw new Error(data?.error || String(res.status));
      }
      router.refresh();
    } catch (err) {
      setError(`La réponse n'a pas été enregistrée (${err instanceof Error ? err.message : "erreur"}). Réessayez.`);
      setSaving(false);
    }
  }

  return (
    <div className="mt-4 space-y-3">
      {options.length > 0 && (
        <div className="flex flex-wrap gap-2">
          {options.map((opt) => (
            <button
              key={opt}
              type="button"
              disabled={saving}
              onClick={() => send({ reponse: opt })}
              className="text-sm px-4 py-2.5 border border-beto-black bg-beto-black text-beto-white hover:bg-beto-gold-dark hover:border-beto-gold-dark disabled:opacity-50 transition-colors"
            >
              {opt}
            </button>
          ))}
        </div>
      )}
      <form
        className="flex flex-wrap gap-2"
        onSubmit={(e) => {
          e.preventDefault();
          if (other.trim()) send({ reponse: other });
        }}
      >
        <label htmlFor={`autre-${id}`} className="sr-only">
          Autre réponse
        </label>
        <input
          id={`autre-${id}`}
          value={other}
          onChange={(e) => setOther(e.target.value)}
          placeholder="Autre réponse…"
          maxLength={1000}
          className="flex-1 min-w-[12rem] text-sm border border-beto-gray-subtle px-3 py-2.5 bg-beto-white focus:outline-none focus:border-beto-gold"
        />
        <button
          type="submit"
          disabled={saving || !other.trim()}
          className="text-sm px-4 py-2.5 border border-beto-gray-subtle hover:border-beto-black disabled:opacity-40 transition-colors"
        >
          Envoyer
        </button>
        <button
          type="button"
          disabled={saving}
          onClick={() => send({ annuler: true })}
          className="text-xs px-3 py-2.5 text-beto-gray-light hover:text-beto-black disabled:opacity-40"
        >
          Plus nécessaire
        </button>
      </form>
      {error && (
        <p role="alert" className="text-sm text-red-700">
          {error}
        </p>
      )}
    </div>
  );
}
