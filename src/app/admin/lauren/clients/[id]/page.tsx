import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft, ChevronRight } from "lucide-react";
import { ORDER_STATUSES, PAYMENT_METHODS, balanceDue, firstName, money, paidTotal } from "@/lib/workspace";
import { currentOrder, dayLabel, inSentence, inTheMaking, nextStepOf, stageOf, timeLabel } from "@/lib/making";
import { parseNotes, type Entry } from "@/lib/timeline";
import { getAdminSession } from "@/lib/adminSession";
import { loadClient } from "../../data";
import AskClaude from "../../AskClaude";
import { Careful, DraftRow, MeetingRow, PageTitle, SectionTitle, StageBar, panel } from "../../parts";
import { ClientDetailsForm, ClientToggles, EditOrderButton, MessagePicker, NewOrderButton, NoteForm, OrderStatusButtons, PaymentForm } from "../../ui";
import ContactBar from "./ContactBar";
import NextStep from "./NextStep";
import Timeline from "./Timeline";

export const metadata = { title: "Client" };

const fmtDate = (iso: string | null) =>
  iso ? new Date(iso.length === 10 ? `${iso}T12:00:00` : iso).toLocaleDateString("en-CA", { month: "short", day: "numeric", year: "numeric", timeZone: "America/Toronto" }) : "—";

/** Stone follow-up (suivi_pierres) in plain words. */
const STONE: Record<string, string> = {
  a_demander: "To order",
  demandee: "Asked the supplier",
  en_stock_fournisseur: "The supplier has it",
  commandee: "Ordered",
  recue: "We have it",
};
const STONE_KIND: Record<string, string> = { centrale: "Center stone", petites: "Small diamonds", couleur: "Birthstones" };

export default async function ClientFile({ params }: PageProps<"/admin/lauren/clients/[id]">) {
  const { id } = await params;
  const [session, { client, orders, submissions, card, meetings, stones, drafts, requests, claudeReady, error }] = await Promise.all([getAdminSession(), loadClient(id)]);
  if (error) return <p role="alert" className="text-sm text-red-700">Could not load this client: {error}</p>;
  if (!client) notFound();

  const now = new Date();
  const name = firstName(client);
  const order = currentOrder(orders);
  const making = inTheMaking(client);
  const next = nextStepOf(client, order, card);
  const balance = order ? balanceDue(order) : null;
  const history: Entry[] = parseNotes(client.notes);
  const fresh = card?.headline ? history.filter((e) => e.date && e.date > card.updated_at.slice(0, 10)).length : 0;
  const forms: Entry[] = submissions.map((s) => ({
    date: new Date(s.created_at).toLocaleDateString("en-CA", { timeZone: "America/Toronto" }),
    time: timeLabel(s.created_at),
    by: null,
    kind: "form",
    text: Object.entries(s.fields ?? {}).filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`).join("\n"),
  }));
  const entries = [...history, ...forms].sort((a, b) => (b.date ?? "").localeCompare(a.date ?? ""));
  const coming = meetings.filter((m) => Date.parse(m.starts_at) > now.getTime() - 2 * 3600 * 1000);
  const ring = order
    ? ([
        ["Ring", order.description],
        ["Stone", [order.stone, order.carat && !/\d\s*ct/i.test(order.stone ?? "") ? `${order.carat} ct` : null].filter(Boolean).join(", ")],
        ["Metal", order.metal],
        ["Finger size", order.ring_size],
        ["Promised for", order.promised_date ? dayLabel(order.promised_date, now) : null],
        ["Notes", order.notes],
      ].filter(([, v]) => v) as [string, string][])
    : [];

  return (
    <div className="space-y-7">
      <div className="space-y-4">
        <Link href={making ? "/admin/lauren/making" : "/admin/lauren/clients"} className="inline-flex items-center gap-1.5 text-sm text-beto-gray min-h-11 -my-2">
          <ArrowLeft size={17} strokeWidth={1.6} aria-hidden /> {making ? "In the making" : "Clients"}
        </Link>
        <PageTitle sub={[client.source, `followed by ${client.owner === "lauren" ? "Lauren" : "Ryan"}`, client.last_contact_at ? `last contact ${inSentence(dayLabel(client.last_contact_at, now))}` : null].filter(Boolean).join(" · ")}>
          {client.full_name || "No name"}
        </PageTitle>
        {(making || client.status === "livre") && <StageBar stage={stageOf(client, order)} named />}
        {card?.careful && <Careful text={card.careful} />}
        <ContactBar phone={client.phone} email={client.email} messengerUrl={client.messenger_url} />
        {making && <NextStep clientId={client.id} text={next.text} owner={next.owner} due={next.due} careful={card?.careful ?? null} written={next.written} />}
      </div>

      {drafts.length > 0 && (
        <section aria-labelledby="dr">
          <SectionTitle id="dr">Draft waiting</SectionTitle>
          <ul className={`${panel} divide-y divide-beto-gray-subtle`}>
            {drafts.map((d) => <DraftRow key={d.draft_id} draft={d} clientName={client.full_name} now={now} />)}
          </ul>
        </section>
      )}

      {coming.length > 0 && (
        <section aria-labelledby="me">
          <SectionTitle id="me">Next meeting</SectionTitle>
          <ul className={`${panel} divide-y divide-beto-gray-subtle`}>{coming.map((m) => <MeetingRow key={m.event_id} meeting={m} now={now} />)}</ul>
        </section>
      )}

      {card?.headline && (
        <section aria-labelledby="wh">
          <SectionTitle id="wh">Where we are</SectionTitle>
          <div className={`${panel} p-4`}>
            <p className="text-base leading-relaxed text-beto-black">{card.headline}</p>
            <p className="text-sm text-beto-gray-light mt-2">
              Written {inSentence(dayLabel(card.updated_at, now))}
              {fresh > 0 && <a href="#history" className="text-beto-gold-dark underline underline-offset-4 ml-1">· {fresh} newer note{fresh === 1 ? "" : "s"} below</a>}
            </p>
          </div>
        </section>
      )}

      <section aria-labelledby="ask">
        <SectionTitle id="ask">Ask Claude</SectionTitle>
        <AskClaude clientId={client.id} items={requests} ready={claudeReady} isOwner={session?.role === "owner"} />
      </section>

      {ring.length > 0 && (
        <section aria-labelledby="ri">
          <SectionTitle id="ri">The ring</SectionTitle>
          <div className={panel}>
            <dl className="divide-y divide-beto-gray-subtle">
              {ring.map(([k, v]) => (
                <div key={k} className="px-4 py-3">
                  <dt className="text-sm text-beto-gray-light">{k}</dt>
                  <dd className="text-base leading-snug text-beto-black whitespace-pre-line">{v}</dd>
                </div>
              ))}
            </dl>
            {stones.filter((s) => STONE_KIND[s.categorie]).length > 0 && (
              <ul className="border-t border-beto-gray-subtle divide-y divide-beto-gray-subtle">
                {stones.filter((s) => STONE_KIND[s.categorie]).map((s) => (
                  <li key={s.id} className="px-4 py-3 flex justify-between gap-4">
                    <span className="min-w-0">
                      <span className="block text-sm text-beto-gray-light">{STONE_KIND[s.categorie]}</span>
                      <span className="block text-[0.9375rem] leading-snug text-beto-black">{s.description}</span>
                    </span>
                    <span className={`shrink-0 text-sm ${s.statut === "a_demander" ? "text-red-700 font-medium" : "text-beto-gold-dark"}`}>{STONE[s.statut] ?? s.statut}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </section>
      )}

      <section aria-labelledby="orders-h" className="space-y-3">
        <SectionTitle id="orders-h">Money{balance && balance > 0 ? `: ${money(balance)} to pay` : ""}</SectionTitle>
        {orders.map((o) => {
          const balance = balanceDue(o);
          const paid = paidTotal(o);
          const margin = o.total_price !== null && o.production_cost !== null ? Number(o.total_price) - Number(o.production_cost) : null;
          const depositPaid = (o.payments ?? []).some((p) => p.kind === "deposit");
          return (
            <article key={o.id} className="bg-beto-white border border-beto-gray-subtle p-5">
              <div className="flex items-start justify-between gap-3">
                <div>
                  <h3 className="font-medium text-beto-black">{o.description || "Order"}</h3>
                  <p className="text-xs text-beto-gray-light">
                    {[o.stone, o.carat ? `${o.carat} ct` : null, o.metal, o.ring_size ? `size ${o.ring_size}` : null].filter(Boolean).join(" · ") || "Details to add"}
                  </p>
                </div>
                <span className="text-xs px-2 py-1 border border-beto-gold text-beto-black whitespace-nowrap">
                  {ORDER_STATUSES.find((s) => s.value === o.status)?.label}
                </span>
              </div>

              <dl className="grid grid-cols-3 gap-2 mt-4 text-center">
                <Money label="Total" value={money(o.total_price)} />
                <Money label="Paid" value={money(paid)} />
                <Money label="Balance" value={balance === null ? "—" : money(balance)} strong={!!balance && balance > 0} />
              </dl>
              <p className="text-xs text-beto-gray-light mt-2">
                {o.quote_number ? `Quote ${o.quote_number} · ` : ""}
                {o.promised_date ? `Promised ${fmtDate(o.promised_date)} · ` : ""}
                {margin !== null ? `Margin ${money(margin)} (internal)` : "Cost to make not entered yet"}
              </p>

              {(o.payments ?? []).length > 0 && (
                <ul className="mt-3 text-sm divide-y divide-beto-gray-subtle border-t border-beto-gray-subtle">
                  {(o.payments ?? [])
                    .slice()
                    .sort((a, b) => a.received_at.localeCompare(b.received_at))
                    .map((p) => (
                      <li key={p.id} className="py-2 flex justify-between gap-2">
                        <span>
                          {fmtDate(p.received_at)} · <span className="capitalize">{p.kind}</span> ·{" "}
                          {PAYMENT_METHODS.find((m) => m.value === p.method)?.label}
                          {p.note ? <span className="text-beto-gray-light"> — {p.note}</span> : null}
                        </span>
                        <span className="font-medium">{money(Number(p.amount))}</span>
                      </li>
                    ))}
                </ul>
              )}

              <div className="flex flex-wrap items-center gap-3 mt-4">
                <OrderStatusButtons order={o} />
                <PaymentForm
                  orderId={o.id}
                  suggested={
                    depositPaid
                      ? { kind: "balance", amount: balance && balance > 0 ? balance : null }
                      : { kind: "deposit", amount: o.deposit_amount }
                  }
                />
                <EditOrderButton clientId={client.id} order={o} />
              </div>
            </article>
          );
        })}
        <NewOrderButton clientId={client.id} />
      </section>

      <section aria-labelledby="msg">
        <SectionTitle id="msg">Write to {name}</SectionTitle>
        <div className={`${panel} px-4 pb-4`}>
          <MessagePicker
            name={name}
            messengerUrl={client.messenger_url}
            initial={order?.status === "ready" ? "ready" : making ? "update" : client.seriousness === "serious" ? "serious" : "checkin"}
            orderStatus={order?.status}
            balance={balance && balance > 0 ? balance : undefined}
          />
        </div>
      </section>

      <section aria-labelledby="history" className="space-y-3">
        <SectionTitle id="history" count={entries.length}>Everything so far</SectionTitle>
        <NoteForm clientId={client.id} />
        <Timeline entries={entries} />
      </section>

      <details className={`${panel} group`}>
        <summary className="flex items-center justify-between px-4 min-h-14 text-base font-medium text-beto-black cursor-pointer list-none">
          Client details
          <ChevronRight size={18} strokeWidth={1.5} className="transition-transform group-open:rotate-90" aria-hidden />
        </summary>
        <div className="px-4 pb-4 space-y-4">
          <p className="text-sm text-beto-gray break-all">{[client.phone, client.email].filter(Boolean).join(" · ") || "No phone or email yet"} · added {fmtDate(client.created_at)}</p>
          <ClientDetailsForm
            clientId={client.id}
            initial={{ name: client.full_name ?? "", phone: client.phone ?? "", email: client.email ?? "", messengerUrl: client.messenger_url ?? "" }}
          />
          <ClientToggles clientId={client.id} serious={client.seriousness === "serious"} paused={client.followups_paused} lost={client.status === "perdu"} />
        </div>
      </details>
    </div>
  );
}

function Money({ label, value, strong = false }: { label: string; value: string; strong?: boolean }) {
  return (
    <div className={`border p-2 ${strong ? "border-beto-gold bg-beto-gold/10" : "border-beto-gray-subtle"}`}>
      <dt className="text-[11px] uppercase tracking-wide text-beto-gray-light">{label}</dt>
      <dd className="text-sm font-medium text-beto-black">{value}</dd>
    </div>
  );
}
