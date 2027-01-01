import { generateVAPIDKeys, sendNotification } from "web-push";
import { getSupabaseAdmin } from "@/lib/supabase";

/**
 * Phone alerts (Web Push). The signing keys are made by the server the first
 * time and stay in the private table app_state: never in this public
 * repository, never in the browser (only the public half goes there).
 */
type Keys = { publicKey: string; privateKey: string };

export async function vapidKeys(): Promise<Keys> {
  const db = getSupabaseAdmin();
  const read = async () => {
    const { data, error } = await db.from("app_state").select("vapid_public, vapid_private").eq("id", 1).maybeSingle();
    if (error) throw error;
    return data?.vapid_public && data.vapid_private ? { publicKey: data.vapid_public as string, privateKey: data.vapid_private as string } : null;
  };
  const existing = await read();
  if (existing) return existing;
  const fresh = generateVAPIDKeys();
  // Two phones opening at the same second must not end up with two key pairs.
  const { error } = await db
    .from("app_state")
    .update({ vapid_public: fresh.publicKey, vapid_private: fresh.privateKey })
    .eq("id", 1)
    .is("vapid_public", null);
  if (error) throw error;
  const saved = await read();
  if (!saved) throw new Error("app_state row is missing");
  return saved;
}

export type PushMessage = { title: string; body: string; url: string; tag: string; badge?: number };

/** Sends to every phone that turned alerts on. Phones that are gone are forgotten. */
export async function sendPush(message: PushMessage, onlyUser?: string): Promise<{ sent: number; failed: number }> {
  const db = getSupabaseAdmin();
  const [subs, staff] = await Promise.all([
    db.from("app_push_subs").select("id, user_id, endpoint, p256dh, auth"),
    db.from("staff_users").select("id, active"),
  ]);
  if (subs.error || staff.error) throw subs.error ?? staff.error;
  // A login switched off on /admin/team stops receiving client names at once.
  const active = new Set((staff.data ?? []).filter((s) => s.active).map((s) => s.id as string));
  const targets = (subs.data ?? []).filter((s) => (s.user_id === "owner" || active.has(s.user_id)) && (!onlyUser || s.user_id === onlyUser));
  if (targets.length === 0) return { sent: 0, failed: 0 };

  const keys = await vapidKeys();
  const results = await Promise.all(
    targets.map(async (s) => {
      try {
        await sendNotification({ endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } }, JSON.stringify(message), {
          vapidDetails: { subject: "https://betojewelry.com", publicKey: keys.publicKey, privateKey: keys.privateKey },
          TTL: 6 * 60 * 60,
          urgency: "high",
          timeout: 8000,
        });
        return true;
      } catch (err) {
        const code = (err as { statusCode?: number }).statusCode;
        if (code === 404 || code === 410) await db.from("app_push_subs").delete().eq("id", s.id);
        else console.error("push failed:", code ?? err);
        return false;
      }
    })
  );
  const sent = results.filter(Boolean).length;
  return { sent, failed: results.length - sent };
}
