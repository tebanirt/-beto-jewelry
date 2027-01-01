import { inTheMaking, currentOrder, nextStepOf, OWNERS } from "@/lib/making";
import { waiting } from "@/lib/drafts";
import { loadApp, loadWorkspace } from "../data";
import { ClientRow, PageTitle, SectionTitle, panel } from "../parts";

export const metadata = { title: "In the making" };

/** Every ring between the deposit and the hand-over, sorted by who has to move. */
export default async function MakingPage() {
  const [{ clients, orders, error }, app] = await Promise.all([loadWorkspace(), loadApp()]);
  const now = new Date();
  const rows = clients.filter(inTheMaking).map((client) => {
    const order = currentOrder(orders.filter((o) => o.client_id === client.id));
    const card = app.cards.get(client.id);
    return {
      client,
      order,
      card,
      next: nextStepOf(client, order, card),
      draft: app.drafts.find((d) => waiting(d, now) && d.to_email && d.to_email === client.email?.toLowerCase()),
      meeting: app.meetings.find((m) => m.client_id === client.id),
    };
  });
  const problem = error ?? app.error;

  return (
    <div className="space-y-7">
      <PageTitle sub={`${rows.length} client${rows.length === 1 ? "" : "s"}. Tap a name to see everything.`}>In the making</PageTitle>
      {problem && <p role="alert" className="text-sm text-red-700">Could not load everything: {problem}</p>}
      {rows.length === 0 && !problem && <p className={`${panel} p-4 text-sm text-beto-gray`}>No ring is being made right now.</p>}
      {OWNERS.map((o) => {
        const list = rows.filter((r) => r.next.owner === o.value).sort((a, b) => (a.next.due ?? "9999").localeCompare(b.next.due ?? "9999"));
        if (list.length === 0) return null;
        return (
          <section key={o.value} aria-labelledby={`g-${o.value}`}>
            <SectionTitle id={`g-${o.value}`} count={list.length}>{o.group}</SectionTitle>
            <ul className={`${panel} divide-y divide-beto-gray-subtle`}>
              {list.map(({ client, order, card, draft, meeting }) => (
                <ClientRow key={client.id} client={client} order={order} card={card} draft={draft} meeting={meeting} now={now} />
              ))}
            </ul>
          </section>
        );
      })}
    </div>
  );
}
