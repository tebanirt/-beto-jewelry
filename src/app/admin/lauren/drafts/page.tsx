import { STALE_AFTER_MS, waiting } from "@/lib/drafts";
import { agoLabel } from "@/lib/making";
import { loadApp, loadWorkspace } from "../data";
import { DraftRow, PageTitle, SectionTitle, panel } from "../parts";

export const metadata = { title: "Drafts" };

export default async function DraftsPage() {
  const [{ clients }, app] = await Promise.all([loadWorkspace(), loadApp()]);
  const now = new Date();
  const byEmail = new Map(clients.filter((c) => c.email).map((c) => [c.email!.toLowerCase(), c]));
  const open = app.drafts.filter((d) => waiting(d, now) || d.status === "sending");
  const later = app.drafts.filter((d) => d.status === "open" && !waiting(d, now));
  const stale = !app.lastSync || now.getTime() - Date.parse(app.lastSync) > STALE_AFTER_MS;
  const list = (drafts: typeof open) => (
    <ul className={`${panel} divide-y divide-beto-gray-subtle`}>
      {drafts.map((d) => <DraftRow key={d.draft_id} draft={d} clientName={d.to_email ? byEmail.get(d.to_email)?.full_name : null} now={now} />)}
    </ul>
  );

  return (
    <div className="space-y-7">
      <PageTitle sub="Read it, then send it. Nothing leaves without your tap.">Drafts to check</PageTitle>
      {app.error && <p role="alert" className="text-sm text-red-700">Could not load the drafts: {app.error}</p>}
      {stale && (
        <p className={`${panel} p-4 text-sm text-beto-black`}>
          {app.lastSync ? `Gmail was last read ${agoLabel(app.lastSync, now)}, so this list may be old. Look in Gmail too.` : "Gmail is not connected to the app yet."}
        </p>
      )}
      {open.length > 0 ? list(open) : !stale && !app.error && <p className={`${panel} p-4 text-sm text-beto-gray`}>No draft is waiting.</p>}
      {later.length > 0 && (
        <section aria-labelledby="later">
          <SectionTitle id="later" count={later.length}>Tomorrow</SectionTitle>
          {list(later)}
        </section>
      )}
    </div>
  );
}
