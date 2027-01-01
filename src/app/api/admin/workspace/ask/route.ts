import { NextResponse } from "next/server";
import { getAdminSession, logActivity } from "@/lib/adminSession";
import { getSupabaseAdmin } from "@/lib/supabase";
import { REQUEST_ID } from "@/lib/ask";
import { assistantSetup, wakeClaude } from "@/lib/assistant";

/** A question for Claude about one client, or about the day when no client is given. */
export async function POST(request: Request) {
  const session = await getAdminSession();
  if (!session) return NextResponse.json({ error: "Not signed in" }, { status: 401 });
  const body = (await request.json()) as { clientId?: string | null; question?: string };
  const question = body.question?.trim().slice(0, 1500) ?? "";
  if (question.length < 2) return NextResponse.json({ error: "Write your question" }, { status: 400 });
  if (body.clientId && !REQUEST_ID.test(body.clientId)) return NextResponse.json({ error: "Unknown client" }, { status: 400 });

  try {
    const { url, token } = await assistantSetup();
    if (!url || !token) return NextResponse.json({ error: "Claude is not connected yet" }, { status: 503 });
    const db = getSupabaseAdmin();
    const { data, error } = await db
      .from("app_requests")
      .insert({ client_id: body.clientId || null, question, asked_by: session.name, asked_user_id: session.userId })
      .select("id")
      .single();
    if (error) throw error;
    const { ok, status } = await wakeClaude(url, token, `request ${data.id}`);
    if (!ok) {
      const answer = status === 429 ? "Too many questions this hour. Try again a little later." : "Claude could not be reached. Try again.";
      const { error: failError } = await db.from("app_requests").update({ status: "failed", answer, done_at: new Date().toISOString(), notified_at: new Date().toISOString() }).eq("id", data.id);
      if (failError) throw failError;
      return NextResponse.json({ error: answer }, { status: 502 });
    }
    await logActivity(session, "ask_claude", body.clientId ? { type: "client", id: body.clientId } : undefined, question.slice(0, 300));
    return NextResponse.json({ success: true, id: data.id });
  } catch (err) {
    console.error("ask error:", err);
    return NextResponse.json({ error: "Server error" }, { status: 500 });
  }
}

/** The answer was read on screen: no need for an alert too. */
export async function PATCH(request: Request) {
  const session = await getAdminSession();
  if (!session) return NextResponse.json({ error: "Not signed in" }, { status: 401 });
  const { id } = (await request.json()) as { id?: string };
  if (!id || !REQUEST_ID.test(id)) return NextResponse.json({ error: "Unknown question" }, { status: 400 });
  const { error } = await getSupabaseAdmin()
    .from("app_requests")
    .update({ notified_at: new Date().toISOString() })
    .eq("id", id)
    .eq("asked_user_id", session.userId)
    .in("status", ["done", "failed"])
    .is("notified_at", null);
  if (error) {
    console.error("ask seen error:", error);
    return NextResponse.json({ error: "Server error" }, { status: 500 });
  }
  return NextResponse.json({ success: true });
}
