import Link from "next/link";
import { ArrowLeft, Paperclip } from "lucide-react";
import { getSupabaseAdmin } from "@/lib/supabase";
import { hasPrice, newText, type AppDraft } from "@/lib/drafts";
import { agoLabel, type ClientCard } from "@/lib/making";
import { Careful, PageTitle, panel } from "../../parts";
import SendDraft from "./SendDraft";

export const metadata = { title: "Draft" };

export default async function DraftPage({ params }: PageProps<"/admin/lauren/drafts/[id]">) {
  const { id } = await params;
  const db = getSupabaseAdmin();
  const { data: draft, error } = await db.from("app_drafts").select("*").eq("draft_id", decodeURIComponent(id)).maybeSingle<AppDraft>();
  const back = (
    <Link href="/admin/lauren/drafts" className="inline-flex items-center gap-1.5 text-sm text-beto-gray min-h-11 -my-2">
      <ArrowLeft size={17} strokeWidth={1.6} aria-hidden /> Drafts
    </Link>
  );
  if (error) return <div className="space-y-4">{back}<p role="alert" className="text-sm text-red-700">Could not load this draft: {error.message}</p></div>;
  if (!draft || draft.status === "gone" || draft.status === "sent") {
    return (
      <div className="space-y-4">
        {back}
        <PageTitle>{draft?.status === "sent" ? "Sent" : "This draft is gone"}</PageTitle>
        <p className="text-base text-beto-gray">
          {draft?.status === "sent" ? `Your email to ${draft.to_name || draft.to_email} left ${draft.closed_at ? agoLabel(draft.closed_at) : ""}.` : "It was sent or deleted in Gmail. Nothing to do here."}
        </p>
      </div>
    );
  }

  const [client, card] = await Promise.all([
    draft.to_email ? db.from("clients").select("id, full_name").eq("email", draft.to_email).maybeSingle() : null,
    draft.client_id ? db.from("client_cards").select("careful").eq("client_id", draft.client_id).maybeSingle<ClientCard>() : null,
  ]);
  const { text, hasHistory } = newText(draft.body);

  return (
    <div className="space-y-4">
      {back}
      <PageTitle sub={`Written ${agoLabel(draft.written_at)}`}>{client?.data?.full_name || draft.to_name || draft.to_email || "No recipient yet"}</PageTitle>
      {card?.data?.careful && <Careful text={card.data.careful} />}
      <article className={panel}>
        <dl className="px-4 py-3 border-b border-beto-gray-subtle text-sm space-y-1">
          <div className="flex gap-2"><dt className="text-beto-gray-light w-15 shrink-0">To</dt><dd className="text-beto-black break-all">{draft.to_email || "Nobody yet"}</dd></div>
          <div className="flex gap-2"><dt className="text-beto-gray-light w-15 shrink-0">Subject</dt><dd className="text-beto-black">{draft.subject || "No subject"}</dd></div>
        </dl>
        <p className="px-4 py-4 text-base leading-relaxed text-beto-black whitespace-pre-line break-words">{text || "This draft is empty."}</p>
        {hasHistory && <p className="px-4 pb-4 text-sm text-beto-gray-light">The earlier emails follow below, as usual.</p>}
        {draft.attachments.length > 0 && (
          <ul className="px-4 py-3 border-t border-beto-gray-subtle text-sm text-beto-black space-y-1.5">
            {draft.attachments.map((f) => <li key={f} className="flex items-center gap-2 break-all"><Paperclip size={15} strokeWidth={1.6} className="shrink-0" aria-hidden /> {f}</li>)}
          </ul>
        )}
      </article>
      <SendDraft
        id={draft.draft_id}
        messageId={draft.message_id}
        to={draft.to_email}
        name={client?.data?.full_name || draft.to_name || draft.to_email || ""}
        sending={draft.status === "sending"}
        leaving={!!draft.send_claimed_at}
        error={draft.send_error}
        price={hasPrice(draft.body)}
      />
      {client?.data && (
        <Link href={`/admin/lauren/clients/${client.data.id}`} className="flex items-center justify-center min-h-12 border border-beto-gray-subtle bg-beto-white text-base text-beto-black">
          See {client.data.full_name?.split(" ")[0]}&apos;s full file
        </Link>
      )}
    </div>
  );
}
