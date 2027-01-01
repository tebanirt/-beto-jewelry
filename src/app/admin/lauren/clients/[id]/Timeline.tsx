"use client";

import { useState } from "react";
import { CalendarDays, CreditCard, FileText, Gem, MessageCircle, PencilLine, Send, StickyNote } from "lucide-react";
import { dayLabel } from "@/lib/making";
import type { Entry, EntryKind } from "@/lib/timeline";

const LOOK: Record<EntryKind, { label: string; Icon: typeof Gem }> = {
  reply: { label: "Client answered", Icon: MessageCircle },
  sent: { label: "We wrote", Icon: Send },
  draft: { label: "Draft", Icon: PencilLine },
  meeting: { label: "Meeting", Icon: CalendarDays },
  money: { label: "Money", Icon: CreditCard },
  ring: { label: "Ring", Icon: Gem },
  form: { label: "Form filled in", Icon: FileText },
  note: { label: "Note", Icon: StickyNote },
};

const FILTERS: { id: string; label: string; kinds: EntryKind[] | null }[] = [
  { id: "all", label: "All", kinds: null },
  { id: "talk", label: "Messages", kinds: ["reply", "sent", "form"] },
  { id: "ring", label: "Ring", kinds: ["ring"] },
  { id: "meeting", label: "Meetings", kinds: ["meeting"] },
  { id: "money", label: "Money", kinds: ["money"] },
];

const PAGE = 8;

function Item({ entry }: { entry: Entry }) {
  const { label, Icon } = LOOK[entry.kind];
  const [open, setOpen] = useState(false);
  const long = entry.text.length > 260;
  return (
    <li className="flex gap-3 px-4 py-3.5">
      <Icon size={18} strokeWidth={1.5} className="shrink-0 mt-0.5 text-beto-gold-dark" aria-hidden />
      <div className="min-w-0 flex-1">
        <p className="text-sm text-beto-gray-light">
          <span className="text-beto-black font-medium">{label}</span>
          {entry.date && ` · ${dayLabel(entry.date)}`}
          {entry.time && `, ${entry.time}`}
          {entry.by && ` · ${entry.by}`}
        </p>
        <p className={`text-[0.9375rem] leading-normal text-beto-black whitespace-pre-line break-words mt-1 ${long && !open ? "line-clamp-4" : ""}`}>{entry.text}</p>
        {long && (
          <button type="button" aria-expanded={open} className="text-sm underline underline-offset-4 text-beto-gold-dark py-1.5" onClick={() => setOpen(!open)}>
            {open ? "Less" : "Read all"}
          </button>
        )}
      </div>
    </li>
  );
}

export default function Timeline({ entries }: { entries: Entry[] }) {
  const [filter, setFilter] = useState("all");
  const [query, setQuery] = useState("");
  const [shown, setShown] = useState(PAGE);
  const kinds = FILTERS.find((f) => f.id === filter)?.kinds;
  const q = query.trim().toLowerCase();
  const list = entries.filter((e) => (!kinds || kinds.includes(e.kind)) && (!q || e.text.toLowerCase().includes(q)));

  return (
    <div className="space-y-3">
      <input
        type="search"
        value={query}
        onChange={(e) => { setQuery(e.target.value); setShown(PAGE); }}
        placeholder="Search in this file (size, engraving…)"
        aria-label="Search in this client's history"
        className="w-full px-3 py-3 border border-beto-gray-subtle bg-beto-white text-base text-beto-black placeholder:text-beto-gray-light focus:outline-none focus:border-beto-gold"
      />
      <div className="flex gap-2 overflow-x-auto -mx-4 px-4 pb-1" role="group" aria-label="Show">
        {FILTERS.map((f) => (
          <button
            key={f.id}
            type="button"
            aria-pressed={filter === f.id}
            onClick={() => { setFilter(f.id); setShown(PAGE); }}
            className={`shrink-0 min-h-10 px-3.5 text-sm border ${filter === f.id ? "bg-beto-black border-beto-black text-white" : "bg-beto-white border-beto-gray-subtle text-beto-black"}`}
          >
            {f.label}
          </button>
        ))}
      </div>
      {list.length === 0 ? (
        <p className="bg-beto-white border border-beto-gray-subtle p-4 text-sm text-beto-gray">{entries.length === 0 ? "Nothing written yet." : "Nothing here with that filter."}</p>
      ) : (
        <ul className="bg-beto-white border border-beto-gray-subtle divide-y divide-beto-gray-subtle">
          {list.slice(0, shown).map((e, i) => <Item key={`${e.date}-${i}-${e.text.slice(0, 20)}`} entry={e} />)}
        </ul>
      )}
      {list.length > shown && (
        <button type="button" className="w-full min-h-12 border border-beto-gray-subtle bg-beto-white text-base text-beto-black" onClick={() => setShown(shown + 20)}>
          Show older ({list.length - shown})
        </button>
      )}
    </div>
  );
}
