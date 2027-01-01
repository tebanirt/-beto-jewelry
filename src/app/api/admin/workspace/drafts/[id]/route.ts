import { NextResponse } from "next/server";
import { getAdminSession, logActivity } from "@/lib/adminSession";
import { getSupabaseAdmin } from "@/lib/supabase";
import { STALE_AFTER_MS, type AppDraft } from "@/lib/drafts";

/** "send" needs the version that was read on screen: a draft changed since is never sent. */
type Body = { action: "send"; messageId: string } | { action: "undo" } | { action: "later" };

export async function PATCH(request: Request, ctx: RouteContext<"/api/admin/workspace/drafts/[id]">) {
  const session = await getAdminSession();
  if (!session) return NextResponse.json({ error: "Not signed in" }, { status: 401 });
  const { id } = await ctx.params;
  const body = (await request.json()) as Body;
  const db = getSupabaseAdmin();

  const [{ data, error }, state] = await Promise.all([
    db.from("app_drafts").select("*").eq("draft_id", id).maybeSingle<AppDraft>(),
    db.from("app_state").select("last_sync_at").eq("id", 1).maybeSingle(),
  ]);
  if (error || state.error) return server(error ?? state.error);
  if (!data) return NextResponse.json({ error: "This draft is gone" }, { status: 404 });
  const now = new Date();

  if (body.action === "send") {
    if (data.status !== "open") return conflict(data.status === "sending" ? "Already on its way" : "This draft already left Gmail");
    if (!data.to_email) return conflict("This draft has no recipient. Open it in Gmail.");
    if (data.message_id !== body.messageId) return conflict("The draft changed. Read the new version first.");
    const last = state.data?.last_sync_at ? Date.parse(state.data.last_sync_at) : 0;
    if (now.getTime() - last > STALE_AFTER_MS) return conflict("Gmail is not answering right now. Send this one from Gmail.");
    const { data: done, error: e } = await db
      .from("app_drafts")
      .update({ status: "sending", send_requested_by: session.name, send_claimed_at: null, send_error: null })
      .eq("draft_id", id)
      .eq("status", "open")
      .eq("message_id", body.messageId)
      .select("draft_id");
    if (e) return server(e);
    if (!done.length) return conflict("The draft changed. Read the new version first.");
    await logActivity(session, "draft_send", data.client_id ? { type: "client", id: data.client_id } : undefined, `${data.to_email} · ${data.subject ?? ""}`.slice(0, 300));
    return NextResponse.json({ success: true });
  }

  if (body.action === "undo") {
    const { data: done, error: e } = await db
      .from("app_drafts")
      .update({ status: "open", send_requested_by: null })
      .eq("draft_id", id)
      .eq("status", "sending")
      .is("send_claimed_at", null)
      .select("draft_id");
    if (e) return server(e);
    if (!done.length) return conflict("Too late, it already left.");
    await logActivity(session, "draft_send_undone", data.client_id ? { type: "client", id: data.client_id } : undefined);
    return NextResponse.json({ success: true });
  }

  if (body.action === "later") {
    const tomorrow = new Date(now.getTime() + 24 * 60 * 60 * 1000);
    const day = tomorrow.toLocaleDateString("en-CA", { timeZone: "America/Toronto" });
    // 13:00 UTC is 8 or 9 am in Montréal, winter and summer.
    const { error: e } = await db.from("app_drafts").update({ snoozed_until: `${day}T13:00:00Z`, alerted_at: null, reminded_at: null }).eq("draft_id", id);
    if (e) return server(e);
    return NextResponse.json({ success: true });
  }
  return NextResponse.json({ error: "Unknown action" }, { status: 400 });
}

const conflict = (error: string) => NextResponse.json({ error }, { status: 409 });
function server(error: unknown) {
  console.error("app draft error:", error);
  return NextResponse.json({ error: "Server error" }, { status: 500 });
}
