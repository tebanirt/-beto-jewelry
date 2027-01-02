// publier-reel : robot des reels d'essai de Beto Jewelry. Tourne toutes les 5 minutes (pg_cron), sans Claude.
// Toujours en reel d'essai, passage MANUEL : jamais dans le fil. Jeton Meta : secret META_TOKEN, jamais écrit ni affiché.
import { createClient } from "jsr:@supabase/supabase-js@2";
const G = "https://graph.facebook.com/v23.0", IG = "17841453213405228";
const FILE = "https://raw.githubusercontent.com/tebanirt/-beto-jewelry/claude/confident-newton-e3wbxx/tools/video/queue.json";
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
const T = (Deno.env.get("META_TOKEN") ?? "").trim();
const now = () => new Date().toISOString();
const err = (r: any) => JSON.stringify(r?.error ?? r).slice(0, 400);
async function api(path: string, body?: Record<string, string>) {
  try {
    const r = await fetch(`${G}/${path}`, { method: body ? "POST" : "GET", headers: { Authorization: `Bearer ${T}` }, body: body ? new URLSearchParams(body) : undefined, signal: AbortSignal.timeout(40000) });
    return await r.json();
  } catch (e) { return { error: { message: String((e as Error).name) } }; }
}
const maj = async (key: string, v: Record<string, unknown>) => { const { error } = await db.from("reel_queue").update({ ...v, updated_at: now() }).eq("key", key); if (error) throw error; };
// Toronto -> UTC
function utc(local: string) {
  const g = new Date(local + ":00Z"), s = new Date(g.toLocaleString("en-US", { timeZone: "America/Toronto" }) + " UTC");
  return new Date(g.getTime() + (g.getTime() - s.getTime())).toISOString();
}
async function charger() {
  const r = await fetch(`${FILE}?t=${Date.now()}`); if (!r.ok) return { ok: false, msg: `file illisible ${r.status}` };
  const L = await r.json(); const { data: vu, error } = await db.from("reel_queue").select("key,status"); if (error) throw error;
  const S = new Map(vu!.map((x: any) => [x.key, x.status])); let n = 0;
  for (const q of L) {
    if (!["attente", "erreur", "pause", undefined].includes(S.get(q.key) as any) || !q.video_url) continue;
    const { error: e } = await db.from("reel_queue").upsert({ key: q.key, publish_at: utc(q.at), audio_id: q.audio_id, ia: !!q.ia, thumb_offset: q.thumb_offset ?? 0, video_url: q.video_url, caption: q.caption, status: "attente", attempts: 0, container_id: null, last_error: null, updated_at: now() });
    if (e) throw e; n++;
  }
  return { ok: true, charges: n };
}
async function publie(q: any, id: string | null) {
  const m = id ? await api(`${id}?fields=permalink,timestamp`) : {};
  const t = m.timestamp ?? now();
  await maj(q.key, { status: "publie", media_id: id, permalink: m.permalink ?? null, published_at: t, last_error: null });
  await db.from("social_reels").update({ status: "published", ig_media_id: id, permalink: m.permalink ?? null, published_at: t, updated_at: now() }).eq("name", "ST_" + q.key);
}
async function tour() {
  const etat = async (ok: boolean, message: string) => { await db.from("reel_robot").upsert({ id: 1, token_ok: ok, message, vu_le: now() }); return { ok, message }; };
  if (!T) return etat(false, "jeton absent");
  const me = await api(`${IG}?fields=username`);
  if (me.username !== "betojewelry") return etat(false, "jeton refusé : " + err(me));
  await etat(true, "en marche");
  const { data: L, error } = await db.from("reel_queue").select("*").in("status", ["attente", "preparation", "publication"]).lte("publish_at", new Date(Date.now() + 20 * 60e3).toISOString()).order("publish_at").limit(3);
  if (error) throw error;
  const { data: der } = await db.from("reel_queue").select("published_at").not("published_at", "is", null).order("published_at", { ascending: false }).limit(1);
  let last = der?.[0] ? Date.parse(der[0].published_at) : 0; const J: unknown[] = [];
  for (const q of L!) {
    if (!q.container_id) {
      if (q.status !== "attente") { await maj(q.key, { status: "attente" }); continue; }
      const f: Record<string, string> = { media_type: "REELS", video_url: q.video_url, caption: q.caption, trial_params: JSON.stringify({ graduation_strategy: "MANUAL" }), thumb_offset: String(q.thumb_offset ?? 0) };
      if (q.audio_id) f.audio_configuration = JSON.stringify({ audio_id: q.audio_id, audio_volume: 100 });
      if (q.ia) f.is_ai_generated = "true";
      const c = await api(`${IG}/media`, f), a = q.attempts + 1;
      if (c.id) await maj(q.key, { container_id: c.id, status: "preparation", attempts: a, last_error: null });
      else await maj(q.key, { status: a >= 6 ? "erreur" : "attente", attempts: a, last_error: err(c) });
      J.push([q.key, c.id ? "conteneur créé" : err(c)]); continue;
    }
    const s = await api(`${q.container_id}?fields=status_code,status`);
    if (s.status_code === "PUBLISHED") { await publie(q, q.media_id); J.push([q.key, "déjà publié"]); continue; }
    if (s.status_code === "ERROR" || s.status_code === "EXPIRED") { await maj(q.key, { container_id: null, status: q.attempts >= 6 ? "erreur" : "attente", last_error: err(s) }); J.push([q.key, err(s)]); continue; }
    if (s.status_code !== "FINISHED") { J.push([q.key, s.status_code ?? err(s)]); continue; }
    if (Date.parse(q.publish_at) > Date.now() || Date.now() - last < 45 * 60e3) { J.push([q.key, "prêt, attend son heure"]); continue; }
    if (q.status === "publication" && Date.now() - Date.parse(q.updated_at) < 4 * 60e3) continue;
    if (q.attempts >= 8) { await maj(q.key, { status: "erreur" }); continue; }
    await maj(q.key, { status: "publication", attempts: q.attempts + 1 });
    const r = await api(`${IG}/media_publish`, { creation_id: q.container_id });
    if (r.id) { await publie(q, r.id); last = Date.now(); J.push([q.key, "publié", r.id]); } else { await maj(q.key, { last_error: err(r) }); J.push([q.key, err(r)]); }
  }
  return { ok: true, journal: J };
}
Deno.serve(async (req: Request) => {
  const { data: k } = await db.from("app_secrets").select("value").eq("name", "reel_robot_key").maybeSingle();
  if (!k?.value || req.headers.get("x-robot-cle") !== k.value) return new Response("non autorisé", { status: 401 });
  try { const b = await req.json().catch(() => ({})); return Response.json(b.action === "charger" ? await charger() : await tour()); }
  catch (e) { return Response.json({ ok: false, erreur: String((e as any)?.message ?? e).slice(0, 300) }, { status: 500 }); }
});
