import Link from "next/link";
import { ChevronRight, TriangleAlert } from "lucide-react";
import { OWNERS, STAGES, agoLabel, dayLabel, inSentence, nextStepOf, stageOf, timeLabel, todayISO, type ClientCard } from "@/lib/making";
import { hasPrice, newText, recipient, type AppDraft } from "@/lib/drafts";
import type { Client } from "@/lib/supabase";
import type { Order } from "@/lib/workspace";
import type { Meeting } from "./data";

export const panel = "bg-beto-white border border-beto-gray-subtle";

export function PageTitle({ children, sub }: { children: React.ReactNode; sub?: React.ReactNode }) {
  return (
    <div>
      <h1 className="font-display text-[1.75rem] leading-tight text-beto-black">{children}</h1>
      {sub && <p className="text-sm text-beto-gray-light mt-1">{sub}</p>}
    </div>
  );
}

export function SectionTitle({ id, children, count, href, link }: { id: string; children: React.ReactNode; count?: number; href?: string; link?: string }) {
  return (
    <div className="flex items-baseline justify-between gap-3 mb-2.5">
      <h2 id={id} className="text-[1.0625rem] font-medium text-beto-black">
        {children}
        {count !== undefined && <span className="ml-2 font-normal text-beto-gray-light">{count}</span>}
      </h2>
      {href && <Link href={href} className="text-sm text-beto-gold-dark underline underline-offset-4 inline-flex items-center min-h-11 -my-3">{link}</Link>}
    </div>
  );
}

/** Five steps, the current one named in words: never colour alone. */
export function StageBar({ stage, named = false }: { stage: number; named?: boolean }) {
  return (
    <div>
      <div className="flex gap-1" aria-hidden>
        {STAGES.map((s, i) => (
          <span key={s} className={`h-1 flex-1 ${i <= stage ? "bg-beto-black" : "bg-beto-gray-subtle"}`} />
        ))}
      </div>
      {named && (
        <div className="flex gap-1 mt-1.5" aria-hidden>
          {STAGES.map((s, i) => (
            <span key={s} className={`flex-1 text-[11px] leading-tight ${i === stage ? "text-beto-black font-medium" : "text-beto-gray-light"}`}>{s}</span>
          ))}
        </div>
      )}
      <p className="sr-only">Stage: {STAGES[stage] ?? "No deposit yet"}</p>
    </div>
  );
}

export function Careful({ text }: { text: string }) {
  return (
    <p className="flex gap-2.5 bg-beto-black text-white text-[0.9375rem] leading-snug p-3.5">
      <TriangleAlert size={18} strokeWidth={1.7} className="shrink-0 mt-0.5 text-beto-gold-light" aria-hidden />
      <span><span className="sr-only">Careful: </span>{text}</span>
    </p>
  );
}

export function ringLine(order: Order | undefined) {
  if (!order) return "Ring details to add";
  const stone = order.stone?.replace(/diamant de laboratoire/i, "").replace(/\b(certifiée?|IGI|LG\d+|E,? VVS2)\b,?/gi, "").replace(/\(.*?\)/g, "").replace(/[\s,·]+/g, " ").trim();
  const line = [stone || order.description?.split(/[,:;+]/)[0], order.metal?.replace(/\(.*?\)/g, "").trim(), order.ring_size ? `size ${order.ring_size.replace(/\s*US.*$/i, "")}` : null].filter(Boolean).join(" · ");
  return line || "Ring details to add";
}

export function ClientRow({ client, order, card, draft, meeting, now }: { client: Client; order?: Order; card?: ClientCard; draft?: AppDraft; meeting?: Meeting; now: Date }) {
  const next = nextStepOf(client, order, card);
  const late = next.due !== null && next.due < todayISO(now);
  return (
    <li>
      <Link href={`/admin/lauren/clients/${client.id}`} className="block px-4 py-4 active:bg-beto-offwhite">
        <span className="flex items-center justify-between gap-3">
          <span className="text-[1.0625rem] font-medium text-beto-black">{client.full_name || "No name"}</span>
          <ChevronRight size={18} strokeWidth={1.5} className="shrink-0 text-beto-gray-light" aria-hidden />
        </span>
        <span className="block text-sm text-beto-gray-light truncate mt-0.5">{ringLine(order)}</span>
        <span className="block mt-2.5"><StageBar stage={stageOf(client, order)} /></span>
        <span className="block text-[0.9375rem] leading-snug text-beto-black mt-2.5">{next.text}</span>
        <span className="flex flex-wrap gap-x-3 gap-y-1 mt-1.5 text-sm">
          {next.due && <span className={late ? "text-red-700 font-medium" : "text-beto-gold-dark"}>{late ? "Was due" : "By"} {inSentence(dayLabel(next.due, now))}</span>}
          {meeting && <span className="text-beto-gold-dark">Meeting {inSentence(dayLabel(meeting.starts_at, now))}, {timeLabel(meeting.starts_at)}</span>}
          {draft && <span className="text-beto-gold-dark font-medium">Draft waiting</span>}
          {card?.careful && (
            <span className="inline-flex items-center gap-1 text-beto-gray"><TriangleAlert size={14} strokeWidth={1.8} aria-hidden /> Read first</span>
          )}
        </span>
      </Link>
    </li>
  );
}

export function DraftRow({ draft, clientName, now }: { draft: AppDraft; clientName?: string | null; now: Date }) {
  const { text } = newText(draft.body);
  return (
    <li>
      <Link href={`/admin/lauren/drafts/${encodeURIComponent(draft.draft_id)}`} className="block px-4 py-4 active:bg-beto-offwhite">
        <span className="flex items-baseline justify-between gap-3">
          <span className="text-[1.0625rem] font-medium text-beto-black truncate">{clientName || recipient(draft)}</span>
          <span className="shrink-0 text-sm text-beto-gray-light">{agoLabel(draft.written_at, now)}</span>
        </span>
        <span className="block text-sm text-beto-black truncate mt-0.5">{draft.subject || "No subject"}</span>
        <span className="text-sm text-beto-gray-light line-clamp-2 mt-1">{text || "Empty draft"}</span>
        <span className="flex flex-wrap gap-x-3 mt-1.5 text-sm text-beto-gold-dark">
          {draft.status === "sending" && <span className="font-medium">Sending…</span>}
          {draft.send_error && <span className="text-red-700">Not sent</span>}
          {hasPrice(draft.body) && <span>Has a price</span>}
          {draft.attachments.length > 0 && <span>{draft.attachments.length} file{draft.attachments.length === 1 ? "" : "s"}</span>}
        </span>
      </Link>
    </li>
  );
}

export function MeetingRow({ meeting, client, now }: { meeting: Meeting; client?: Client; now: Date }) {
  const row = (
    <>
      <span className="w-21 shrink-0 text-sm text-beto-gold-dark">
        <span className="block font-medium">{dayLabel(meeting.starts_at, now)}</span>
        <span className="block">{timeLabel(meeting.starts_at)}</span>
      </span>
      <span className="min-w-0 flex-1">
        <span className="block text-base font-medium text-beto-black truncate">{client?.full_name || meeting.title}</span>
        <span className="block text-sm text-beto-gray-light truncate">{[client ? meeting.title : null, meeting.place].filter(Boolean).join(" · ")}</span>
      </span>
    </>
  );
  const cls = "flex items-center gap-3 px-4 py-3.5 active:bg-beto-offwhite";
  return <li>{client ? <Link href={`/admin/lauren/clients/${client.id}`} className={cls}>{row}</Link> : <div className={cls}>{row}</div>}</li>;
}

export const ownerLabel = (v: string) => OWNERS.find((o) => o.value === v)?.short ?? v;
