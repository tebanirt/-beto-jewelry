import { NextResponse } from "next/server";
import { getAdminSession, logActivity } from "@/lib/adminSession";
import { getSupabaseAdmin } from "@/lib/supabase";
import { sendPush, vapidKeys } from "@/lib/push";

/** Public half of the signing key, needed by the phone to turn alerts on. */
export async function GET() {
  const session = await getAdminSession();
  if (!session) return NextResponse.json({ error: "Not signed in" }, { status: 401 });
  try {
    return NextResponse.json({ key: (await vapidKeys()).publicKey });
  } catch (err) {
    console.error("vapid error:", err);
    return NextResponse.json({ error: "Alerts are not ready yet" }, { status: 500 });
  }
}

type Body =
  | { action: "on"; subscription: { endpoint?: string; keys?: { p256dh?: string; auth?: string } }; device?: string }
  | { action: "off"; endpoint: string }
  | { action: "test" };

export async function POST(request: Request) {
  const session = await getAdminSession();
  if (!session) return NextResponse.json({ error: "Not signed in" }, { status: 401 });
  const body = (await request.json()) as Body;
  const db = getSupabaseAdmin();

  if (body.action === "on") {
    const { endpoint, keys } = body.subscription ?? {};
    if (!endpoint?.startsWith("https://") || !keys?.p256dh || !keys.auth) return NextResponse.json({ error: "This phone did not give a valid address" }, { status: 400 });
    const { error } = await db.from("app_push_subs").upsert(
      { user_id: session.userId, user_name: session.name, endpoint, p256dh: keys.p256dh, auth: keys.auth, device: body.device?.slice(0, 120) ?? null },
      { onConflict: "endpoint" }
    );
    if (error) return bad("push on", error);
    await logActivity(session, "alerts_on", undefined, body.device?.slice(0, 120));
    return NextResponse.json({ success: true });
  }
  if (body.action === "off") {
    const { error } = await db.from("app_push_subs").delete().eq("endpoint", body.endpoint);
    if (error) return bad("push off", error);
    await logActivity(session, "alerts_off");
    return NextResponse.json({ success: true });
  }
  if (body.action === "test") {
    try {
      const { sent } = await sendPush({ title: "Alerts are on", body: "You'll get one like this when a draft is waiting.", url: "/admin/lauren", tag: "test" }, session.userId);
      return sent > 0 ? NextResponse.json({ success: true }) : NextResponse.json({ error: "No phone received it. Turn alerts off and on again." }, { status: 502 });
    } catch (err) {
      return bad("push test", err);
    }
  }
  return NextResponse.json({ error: "Unknown action" }, { status: 400 });
}

function bad(where: string, error: unknown) {
  console.error(`${where} error:`, error);
  return NextResponse.json({ error: "Server error" }, { status: 500 });
}
