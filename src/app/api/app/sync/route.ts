import { NextResponse } from "next/server";
import { getSupabaseAdmin } from "@/lib/supabase";
import { ALERT_AFTER_MS, REMIND_AFTER_MS, recipient, waiting, type AppDraft } from "@/lib/drafts";
import { appendNote, followupsDue } from "@/lib/workspace";
import { dayLabel, timeLabel, todayISO } from "@/lib/making";
import { sendPush } from "@/lib/push";
import type { Client } from "@/lib/supabase";
import type { AppRequest } from "@/lib/ask";

/**
 * Called every minute by the Google script on betojewlz@gmail.com
 * (tools/app-lauren/Code.gs). It mirrors the Gmail drafts and the calendar,
 * alerts the phone when a draft waits more than 2 minutes, and hands the
 * script the drafts Lauren approved with "Send".
 */
type Detail = { id: string; m: string; to?: string; name?: string; subject?: string; body?: string; files?: string[]; at?: string };
type CalendarEvent = { id: string; title: string; start: string; end: string; place?: string; guests?: string[]; note?: string };
type Body = {
  drafts?: { id: string; m: string }[];
  details?: Detail[];
  sent?: { id: string; ok: boolean; error?: string }[];
  events?: CalendarEvent[];
};

const OWN = "betojewlz@gmail.com";
const plain = (s: string) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

export async function POST(request: Request) {
  const db = getSupabaseAdmin();
  const secret = request.headers.get("x-beto-secret") ?? "";
  const { data: ok, error: secretError } = await db.rpc("app_sync_ok", { p_secret: secret });
  if (secretError) {
    console.error("app_sync_ok error:", secretError);
    return NextResponse.json({ error: "Server error" }, { status: 500 });
  }
  if (ok !== true) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const body = (await request.json()) as Body;
  const now = new Date();
  const nowISO = now.toISOString();
  const fail = (where: string, error: unknown) => {
    console.error(`app sync ${where}:`, error);
    return NextResponse.json({ error: where }, { status: 500 });
  };

  const { data: knownData, error: knownError } = await db.from("app_drafts").select("*").in("status", ["open", "sending"]);
  if (knownError) return fail("read drafts", knownError);
  const known = new Map((knownData as AppDraft[]).map((d) => [d.draft_id, d]));

  // 1. What the script just sent for Lauren.
  for (const s of body.sent ?? []) {
    const draft = known.get(s.id);
    if (!draft) continue;
    if (s.ok) {
      const { error } = await db.from("app_drafts").update({ status: "sent", closed_at: nowISO, send_error: null }).eq("draft_id", s.id);
      if (error) return fail("mark sent", error);
      await noteSent(draft, now);
      known.delete(s.id);
    } else {
      const reason = s.error === "changed" ? "The draft changed in Gmail after you read it. Read it again, then send." : "Gmail could not send it. Try again, or open Gmail.";
      const { error } = await db
        .from("app_drafts")
        .update({ status: "open", send_error: reason, send_claimed_at: null, send_requested_by: null })
        .eq("draft_id", s.id);
      if (error) return fail("mark failed", error);
      known.set(s.id, { ...draft, status: "open", send_claimed_at: null, send_error: reason });
    }
  }

  // 2. New or changed drafts, with their text.
  if (body.details?.length) {
    const emails = [...new Set(body.details.map((d) => d.to?.toLowerCase()).filter((e): e is string => !!e))];
    const byEmail = new Map<string, string>();
    if (emails.length) {
      const { data, error } = await db.from("clients").select("id, email").in("email", emails);
      if (error) return fail("match clients", error);
      for (const c of data) byEmail.set((c.email as string).toLowerCase(), c.id as string);
    }
    const rows = body.details.map((d) => ({
      draft_id: d.id,
      message_id: d.m,
      to_email: d.to?.toLowerCase() || null,
      to_name: d.name || null,
      subject: d.subject || null,
      body: d.body?.slice(0, 20000) || null,
      attachments: d.files ?? [],
      client_id: d.to ? byEmail.get(d.to.toLowerCase()) ?? null : null,
      written_at: d.at ?? nowISO,
      // A changed draft is a new draft to check: the alert starts over.
      status: "open" as const,
      alerted_at: null,
      reminded_at: null,
      snoozed_until: null,
      send_requested_by: null,
      send_claimed_at: null,
      send_error: known.get(d.id)?.status === "sending" ? "The draft changed in Gmail after you read it. Read it again, then send." : null,
      closed_at: null,
    }));
    const { data, error } = await db.from("app_drafts").upsert(rows, { onConflict: "draft_id" }).select("*");
    if (error) return fail("save drafts", error);
    for (const d of data as AppDraft[]) known.set(d.draft_id, d);
  }

  // 3. Drafts that left Gmail: sent or deleted there.
  const need: string[] = [];
  const send: { id: string; m: string }[] = [];
  if (body.drafts) {
    const live = new Map(body.drafts.map((d) => [d.id, d.m]));
    const gone = [...known.values()].filter((d) => !live.has(d.draft_id));
    for (const d of gone) {
      // "sending" and no longer in Gmail: it left, only the answer got lost.
      const left = d.status === "sending" && d.send_claimed_at;
      const { error } = await db.from("app_drafts").update({ status: left ? "sent" : "gone", closed_at: nowISO }).eq("draft_id", d.draft_id);
      if (error) return fail("close drafts", error);
      if (left) await noteSent(d, now);
      known.delete(d.draft_id);
    }
    for (const d of body.drafts) if (known.get(d.id)?.message_id !== d.m) need.push(d.id);

    // 4. Approved by Lauren: hand them to the script once.
    for (const d of known.values()) {
      if (d.status !== "sending" || need.includes(d.draft_id)) continue;
      if (d.send_claimed_at && now.getTime() - Date.parse(d.send_claimed_at) < 3 * 60 * 1000) continue;
      const { data: claimed, error } = await db
        .from("app_drafts")
        .update({ send_claimed_at: nowISO })
        .eq("draft_id", d.draft_id)
        .eq("status", "sending")
        .select("draft_id");
      if (error) return fail("claim send", error);
      if (claimed.length) send.push({ id: d.draft_id, m: d.message_id });
    }
  }

  // 5. Calendar.
  if (body.events) {
    const problem = await saveEvents(body.events);
    if (problem) return fail("save events", problem);
  }

  // 6. Alerts, from 8 am to 9 pm. What came in at night waits for the morning.
  const hour = Number(now.toLocaleString("en-US", { hour: "numeric", hourCycle: "h23", timeZone: "America/Toronto" }));
  let alerted = 0;
  if (hour >= 8 && hour < 21) {
    const open = [...known.values()].filter((d) => waiting(d, now));
    const forSomeone = open.filter((d) => d.to_email && d.to_email !== OWN);
    const age = (d: AppDraft) => now.getTime() - Date.parse(d.written_at);
    const fresh = forSomeone.filter((d) => !d.alerted_at && age(d) >= ALERT_AFTER_MS);
    const late = forSomeone.filter((d) => d.alerted_at && !d.reminded_at && now.getTime() - Date.parse(d.alerted_at) >= REMIND_AFTER_MS);
    const due = [...fresh, ...late];
    if (due.length) {
      const one = due.length === 1 ? due[0] : null;
      const { sent } = await sendPush({
        title: one ? `${late.length ? "Still waiting" : "Draft to check"}: ${recipient(one)}` : `${due.length} drafts to check`,
        body: one ? one.subject || "Read it, then send it." : due.slice(0, 4).map(recipient).join(", ") + (due.length > 4 ? "…" : ""),
        url: one ? `/admin/lauren/drafts/${encodeURIComponent(one.draft_id)}` : "/admin/lauren/drafts",
        tag: one ? `draft-${one.draft_id}` : "drafts",
        badge: forSomeone.length,
      });
      alerted = sent;
      // Marked only when a phone really got it, so nothing is lost before setup.
      if (sent > 0) {
        for (const [list, column] of [[fresh, "alerted_at"], [late, "reminded_at"]] as const) {
          if (!list.length) continue;
          const { error } = await db.from("app_drafts").update({ [column]: nowISO }).in("draft_id", list.map((d) => d.draft_id));
          if (error) return fail("mark alerts", error);
        }
      }
    }
    await morning(now, hour, forSomeone.length);
  }

  // 7. Claude answered: tell the person who asked, unless they already read it.
  const answersProblem = await alertAnswers(now);
  if (answersProblem) return fail("answers", answersProblem);

  const { error: stampError } = await db.from("app_state").update({ last_sync_at: nowISO }).eq("id", 1);
  if (stampError) return fail("stamp", stampError);
  return NextResponse.json({ need, send, alerted });
}

/** The client's file says by itself what was sent, when and by whom. */
async function noteSent(draft: AppDraft, now: Date) {
  if (!draft.client_id) return;
  const db = getSupabaseAdmin();
  const { data, error } = await db.from("clients").select("notes").eq("id", draft.client_id).maybeSingle();
  if (error || !data) return console.error("noteSent read error:", error);
  const { error: writeError } = await db
    .from("clients")
    .update({
      notes: appendNote(data.notes, draft.send_requested_by ?? "App", `Email sent from the app: "${draft.subject ?? "no subject"}"`, now),
      last_contact_at: now.toISOString(),
      updated_at: now.toISOString(),
    })
    .eq("id", draft.client_id);
  if (writeError) console.error("noteSent write error:", writeError);
}

async function alertAnswers(now: Date) {
  const db = getSupabaseAdmin();
  const { data, error } = await db.from("app_requests").select("*, clients(full_name)").in("status", ["done", "failed"]).is("notified_at", null).order("created_at").limit(10);
  if (error) return error;
  for (const r of data as (AppRequest & { clients: { full_name: string | null } | null })[]) {
    // Claimed first: two passes must not ring twice.
    const { data: claimed, error: claimError } = await db.from("app_requests").update({ notified_at: now.toISOString() }).eq("id", r.id).is("notified_at", null).select("id");
    if (claimError) return claimError;
    if (!claimed.length) continue;
    await sendPush(
      {
        title: r.clients?.full_name ? `Claude answered: ${r.clients.full_name}` : "Claude answered",
        body: (r.answer ?? "Open the app to read it.").slice(0, 140),
        url: r.client_id ? `/admin/lauren/clients/${r.client_id}#ask` : "/admin/lauren#ask",
        tag: `ask-${r.id}`,
      },
      r.asked_user_id
    );
  }
  return null;
}

/** Keeps only meetings with a client; anything else in the calendar is ignored. */
async function saveEvents(events: CalendarEvent[]) {
  const db = getSupabaseAdmin();
  const { data: clients, error } = await db.from("clients").select("id, full_name, email");
  if (error) return error;
  const rows = events
    .filter((e) => !/^fiche client/i.test(e.title))
    .map((e) => {
      const guests = (e.guests ?? []).map((g) => g.toLowerCase());
      const words = ` ${plain(`${e.title} ${e.note ?? ""}`).replace(/[^a-z0-9]+/g, " ")} `;
      const client =
        clients.find((c) => c.email && guests.includes((c.email as string).toLowerCase())) ??
        clients.find((c) => {
          const name = plain(c.full_name ?? "").replace(/[^a-z0-9]+/g, " ").trim();
          return name.includes(" ") && words.includes(` ${name} `);
        });
      return { e, client_id: (client?.id as string | undefined) ?? null, calendly: /calendly/i.test(e.note ?? "") };
    })
    .filter((r) => r.client_id || r.calendly)
    .map(({ e, client_id }) => ({ event_id: e.id, client_id, title: e.title.slice(0, 200), starts_at: e.start, ends_at: e.end, place: e.place?.slice(0, 300) || null }));
  if (rows.length) {
    const { error: upsertError } = await db.from("app_events").upsert(rows, { onConflict: "event_id" });
    if (upsertError) return upsertError;
  }
  // Cancelled or moved out of the window: forgotten. Past meetings are kept.
  let stale = db.from("app_events").delete().gte("starts_at", new Date().toISOString());
  if (rows.length) stale = stale.not("event_id", "in", `(${rows.map((r) => `"${r.event_id.replace(/["\\]/g, "")}"`).join(",")})`);
  const { error: deleteError } = await stale;
  return deleteError;
}

/** One message at 8:30: the day in one line. */
async function morning(now: Date, hour: number, drafts: number) {
  const minute = Number(now.toLocaleString("en-US", { minute: "numeric", timeZone: "America/Toronto" }));
  if (hour !== 8 || minute < 30) return;
  const db = getSupabaseAdmin();
  const today = todayISO(now);
  const { data: first, error } = await db.from("app_state").update({ last_morning_on: today }).eq("id", 1).or(`last_morning_on.is.null,last_morning_on.neq.${today}`).select("id");
  if (error) return console.error("morning error:", error);
  if (!first.length) return;
  const [clients, events, cards] = await Promise.all([
    db.from("clients").select("*").eq("owner", "lauren"),
    db.from("app_events").select("title, starts_at").gte("starts_at", now.toISOString()).lte("starts_at", new Date(now.getTime() + 20 * 3600 * 1000).toISOString()).order("starts_at"),
    db.from("client_cards").select("client_id").eq("next_owner", "lauren"),
  ]);
  const follow = followupsDue((clients.data ?? []) as Client[], now).length;
  const meetings = (events.data ?? []).filter((e) => dayLabel(e.starts_at, now) === "Today");
  const parts = [
    drafts ? `${drafts} draft${drafts === 1 ? "" : "s"} to check` : null,
    cards.data?.length ? `${cards.data.length} ring${cards.data.length === 1 ? "" : "s"} waiting on you` : null,
    follow ? `${follow} follow-up${follow === 1 ? "" : "s"}` : null,
    meetings.length ? `first meeting at ${timeLabel(meetings[0].starts_at)}` : null,
  ].filter(Boolean);
  if (parts.length) await sendPush({ title: "Good morning", body: parts.join(" · "), url: "/admin/lauren", tag: "morning", badge: drafts });
}
