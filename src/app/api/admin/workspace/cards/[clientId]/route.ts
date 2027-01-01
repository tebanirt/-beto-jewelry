import { NextResponse } from "next/server";
import { getAdminSession, logActivity } from "@/lib/adminSession";
import { getSupabaseAdmin } from "@/lib/supabase";
import { appendNote } from "@/lib/workspace";
import { OWNERS, type NextOwner } from "@/lib/making";

type Body =
  | { action: "save"; nextStep: string; owner: NextOwner; dueOn?: string | null; careful?: string | null }
  | { action: "done" };

/** The next step of one client. "done" also writes it in the client's history. */
export async function PATCH(request: Request, ctx: RouteContext<"/api/admin/workspace/cards/[clientId]">) {
  const session = await getAdminSession();
  if (!session) return NextResponse.json({ error: "Not signed in" }, { status: 401 });
  const { clientId } = await ctx.params;
  const body = (await request.json()) as Body;
  const db = getSupabaseAdmin();
  const now = new Date();
  const stamp = { updated_at: now.toISOString(), updated_by: session.name };

  if (body.action === "save") {
    const nextStep = body.nextStep?.trim();
    if (!nextStep) return NextResponse.json({ error: "Write the next step" }, { status: 400 });
    if (!OWNERS.some((o) => o.value === body.owner)) return NextResponse.json({ error: "Who does it?" }, { status: 400 });
    if (body.dueOn && !/^\d{4}-\d{2}-\d{2}$/.test(body.dueOn)) return NextResponse.json({ error: "Check the date" }, { status: 400 });
    const { error } = await db.from("client_cards").upsert(
      { client_id: clientId, next_step: nextStep.slice(0, 300), next_owner: body.owner, due_on: body.dueOn || null, careful: body.careful?.trim().slice(0, 300) || null, ...stamp },
      { onConflict: "client_id" }
    );
    if (error) return server(error);
    await logActivity(session, "next_step", { type: "client", id: clientId }, nextStep.slice(0, 300));
    return NextResponse.json({ success: true });
  }

  if (body.action === "done") {
    const [card, client] = await Promise.all([
      db.from("client_cards").select("next_step").eq("client_id", clientId).maybeSingle(),
      db.from("clients").select("notes").eq("id", clientId).maybeSingle(),
    ]);
    if (card.error || client.error) return server(card.error ?? client.error);
    if (!card.data?.next_step || !client.data) return NextResponse.json({ error: "Nothing to mark done" }, { status: 409 });
    const { error: noteError } = await db
      .from("clients")
      .update({ notes: appendNote(client.data.notes, session.name, `Done: ${card.data.next_step}`, now), updated_at: now.toISOString() })
      .eq("id", clientId);
    if (noteError) return server(noteError);
    const { error } = await db.from("client_cards").update({ next_step: null, next_owner: null, due_on: null, ...stamp }).eq("client_id", clientId);
    if (error) return server(error);
    await logActivity(session, "next_step_done", { type: "client", id: clientId }, card.data.next_step);
    return NextResponse.json({ success: true });
  }
  return NextResponse.json({ error: "Unknown action" }, { status: 400 });
}

function server(error: unknown) {
  console.error("client card error:", error);
  return NextResponse.json({ error: "Server error" }, { status: 500 });
}
