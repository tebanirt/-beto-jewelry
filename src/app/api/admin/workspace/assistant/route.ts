import { NextResponse } from "next/server";
import { getAdminSession, logActivity } from "@/lib/adminSession";
import { getSupabaseAdmin } from "@/lib/supabase";
import { assistantSetup, wakeClaude } from "@/lib/assistant";

/** Rayane pastes the key of the Claude task here. It is tried first, kept privately, and never shown again. */
export async function POST(request: Request) {
  const session = await getAdminSession();
  if (session?.role !== "owner") return NextResponse.json({ error: "Only Ryan can do this" }, { status: 403 });
  const body = (await request.json()) as { token?: string };
  const token = body.token?.trim() ?? "";
  if (token.length < 20 || /\s/.test(token)) return NextResponse.json({ error: "This does not look like the whole token. Copy it again." }, { status: 400 });
  try {
    const { url } = await assistantSetup();
    if (!url) return NextResponse.json({ error: "The Claude task is not set up yet" }, { status: 503 });
    const { ok, status } = await wakeClaude(url, token, "connection test");
    if (!ok) {
      const refused = status === 401 || status === 403;
      return NextResponse.json({ error: refused ? "Claude refused this token. Generate a new one and paste it here." : "Claude could not be reached. Try again in a minute." }, { status: 502 });
    }
    const { error } = await getSupabaseAdmin().from("app_state").update({ ai_token: token }).eq("id", 1);
    if (error) throw error;
    await logActivity(session, "claude_connected");
    return NextResponse.json({ success: true });
  } catch (err) {
    console.error("assistant setup error:", err);
    return NextResponse.json({ error: "Server error" }, { status: 500 });
  }
}
