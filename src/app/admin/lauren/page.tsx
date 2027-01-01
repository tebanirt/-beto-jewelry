import Link from "next/link";
import { getAdminSession } from "@/lib/adminSession";
import { followupsDue, firstName } from "@/lib/workspace";
import { agoLabel, currentOrder, inTheMaking, nextStepOf } from "@/lib/making";
import { STALE_AFTER_MS, waiting } from "@/lib/drafts";
import { parseNotes } from "@/lib/timeline";
import { loadApp, loadWorkspace } from "./data";
import { FollowupActions, QuickAdd } from "./ui";
import Alerts from "./Alerts";
import AskClaude from "./AskClaude";
import { ClientRow, DraftRow, MeetingRow, PageTitle, SectionTitle, panel } from "./parts";

export const metadata = { title: "Today" };

const WEEK = 7 * 24 * 3600 * 1000;

export default async function TodayPage({ searchParams }: PageProps<"/admin/lauren">) {
  const session = await getAdminSession();
  const { view } = await searchParams;
  const showAll = view === "all";
  const [{ clients, orders, error }, app] = await Promise.all([loadWorkspace(), loadApp()]);
  const now = new Date();
  const byId = new Map(clients.map((c) => [c.id, c]));
  const byEmail = new Map(clients.filter((c) => c.email).map((c) => [c.email!.toLowerCase(), c]));

  const drafts = app.drafts.filter((d) => waiting(d, now) || d.status === "sending");
  const meetings = app.meetings.filter((m) => Date.parse(m.starts_at) < now.getTime() + WEEK);
  const yours = clients
    .filter(inTheMaking)
    .map((client) => {
      const order = currentOrder(orders.filter((o) => o.client_id === client.id));
      return { client, order, next: nextStepOf(client, order, app.cards.get(client.id)) };
    })
    .filter((r) => r.next.owner === "lauren")
    .sort((a, b) => (a.next.due ?? "9999").localeCompare(b.next.due ?? "9999"));

  // Lauren's own clients by default; Ryan's clients have their own email agent.
  const mine = session?.role === "owner" || showAll ? clients : clients.filter((c) => c.owner === "lauren");
  const followups = followupsDue(mine, now);

  const hour = Number(now.toLocaleString("en-US", { hour: "numeric", hourCycle: "h23", timeZone: "America/Toronto" }));
  const today = now.toLocaleDateString("en-US", { weekday: "long", month: "long", day: "numeric", timeZone: "America/Toronto" });
  const greeting = `${hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening"}, ${session?.name?.split(" ")[0] ?? ""}`;
  const problem = error ?? app.error;
  const quiet = drafts.length === 0 && yours.length === 0;

  return (
    <div className="space-y-8">
      <PageTitle sub={today}>{greeting}</PageTitle>
      {problem && <p role="alert" className="text-sm text-red-700">Could not load everything: {problem}</p>}

      <Alerts compact />

      {drafts.length > 0 && (
        <section aria-labelledby="d">
          <SectionTitle id="d" count={drafts.length} href="/admin/lauren/drafts" link="See all">Drafts to check</SectionTitle>
          <ul className={`${panel} divide-y divide-beto-gray-subtle`}>
            {drafts.slice(0, 3).map((d) => (
              <DraftRow key={d.draft_id} draft={d} clientName={d.to_email ? byEmail.get(d.to_email)?.full_name : null} now={now} />
            ))}
          </ul>
        </section>
      )}

      {meetings.length > 0 && (
        <section aria-labelledby="m">
          <SectionTitle id="m">Meetings this week</SectionTitle>
          <ul className={`${panel} divide-y divide-beto-gray-subtle`}>
            {meetings.map((m) => <MeetingRow key={m.event_id} meeting={m} client={m.client_id ? byId.get(m.client_id) : undefined} now={now} />)}
          </ul>
        </section>
      )}

      <section aria-labelledby="y">
        <SectionTitle id="y" count={yours.length} href="/admin/lauren/making" link="All rings">Waiting on you</SectionTitle>
        {yours.length === 0 ? (
          <p className={`${panel} p-4 text-sm text-beto-gray`}>{quiet ? "Nothing is waiting on you." : "No ring is waiting on you."}</p>
        ) : (
          <ul className={`${panel} divide-y divide-beto-gray-subtle`}>
            {yours.map(({ client, order }) => (
              <ClientRow
                key={client.id}
                client={client}
                order={order}
                card={app.cards.get(client.id)}
                draft={drafts.find((d) => d.to_email && d.to_email === client.email?.toLowerCase())}
                meeting={app.meetings.find((m) => m.client_id === client.id)}
                now={now}
              />
            ))}
          </ul>
        )}
      </section>

      <section aria-labelledby="ask">
        <SectionTitle id="ask">Ask Claude</SectionTitle>
        <AskClaude items={app.requests} ready={app.claudeReady} isOwner={session?.role === "owner"} />
      </section>

      <section aria-labelledby="fu">
        <SectionTitle
          id="fu"
          count={followups.length}
          href={session?.role === "owner" ? undefined : showAll ? "/admin/lauren" : "/admin/lauren?view=all"}
          link={showAll ? "Only my clients" : "Include Ryan's"}
        >
          New clients to follow up
        </SectionTitle>
        {followups.length === 0 ? (
          <p className={`${panel} p-4 text-sm text-beto-gray`}>Nobody to follow up today.</p>
        ) : (
          <ul className="space-y-3">
            {followups.slice(0, 12).map(({ client, daysQuiet }) => {
              const last = parseNotes(client.notes)[0]?.text;
              return (
                <li key={client.id} className={`${panel} p-4`}>
                  <Link href={`/admin/lauren/clients/${client.id}`} className="flex items-center min-h-11 -my-2 text-[1.0625rem] font-medium text-beto-black">
                    {client.full_name || "No name"}
                    {client.seriousness === "serious" && <span className="ml-2 text-sm font-normal text-beto-gold-dark">Serious</span>}
                  </Link>
                  <p className="text-sm text-beto-gray-light mt-0.5">
                    Quiet for {daysQuiet} day{daysQuiet === 1 ? "" : "s"}{client.source ? ` · ${client.source}` : ""}
                  </p>
                  {last && <p className="text-sm text-beto-gray mt-2 line-clamp-2">{last}</p>}
                  <FollowupActions clientId={client.id} name={firstName(client)} serious={client.seriousness === "serious"} messengerUrl={client.messenger_url} />
                </li>
              );
            })}
          </ul>
        )}
        {followups.length > 12 && <p className="text-sm text-beto-gray-light mt-3">And {followups.length - 12} more, after these.</p>}
      </section>

      <QuickAdd compact />

      <p className="text-xs text-beto-gray-light">
        {app.lastSync
          ? now.getTime() - Date.parse(app.lastSync) > STALE_AFTER_MS
            ? `Gmail was last read ${agoLabel(app.lastSync, now)}. Tell Ryan if this stays.`
            : `Gmail read ${agoLabel(app.lastSync, now)}.`
          : "Gmail is not connected to the app yet."}
      </p>
    </div>
  );
}
