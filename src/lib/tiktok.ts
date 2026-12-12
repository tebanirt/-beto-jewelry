import { createCipheriv, createDecipheriv, createHash, hkdfSync, randomBytes } from "crypto";
import { getSupabaseAdmin } from "@/lib/supabase";

/**
 * Connexion TikTok de @betojewelry (app « BetoAgent », sandbox : TikTok
 * n'approuve pas un outil qui publie seulement sur ses propres comptes, voir
 * docs/business-ops-brief.md §10).
 *
 * - Rayane connecte son compte une fois : /api/tiktok/connect → TikTok →
 *   /api/tiktok/callback. Les jetons sont gardés chiffrés dans `tiktok_auth`.
 * - L'agent vidéo obtient un jeton d'accès (24 h) par /api/tiktok/token avec
 *   un code à usage unique (`agent_nonces`). Le secret de l'app reste ici,
 *   seul le site le connaît (Vercel : TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET).
 */

export const TIKTOK_REDIRECT_URI = "https://betojewelry.com/api/tiktok/callback";
// Seulement ce que la sandbox donne : `video.list` n'est plus offert aux
// nouvelles apps TikTok (nov. 2026) et le demander bloque toute la connexion.
export const TIKTOK_SCOPES = "user.info.basic,video.upload";
export const TIKTOK_STATE_COOKIE = "beto_tiktok_state";

const AUTHORIZE_URL = "https://www.tiktok.com/v2/auth/authorize/";
const TOKEN_URL = "https://open.tiktokapis.com/v2/oauth/token/";
const NONCE_TTL_MS = 10 * 60 * 1000;
const REFRESH_MARGIN_MS = 10 * 60 * 1000;

function clientCredentials() {
  const key = process.env.TIKTOK_CLIENT_KEY;
  const secret = process.env.TIKTOK_CLIENT_SECRET;
  if (!key || !secret) throw new Error("TIKTOK_CLIENT_KEY or TIKTOK_CLIENT_SECRET is not configured");
  return { key, secret };
}

export function authorizeUrl(state: string): string {
  const url = new URL(AUTHORIZE_URL);
  url.searchParams.set("client_key", clientCredentials().key);
  url.searchParams.set("response_type", "code");
  url.searchParams.set("scope", TIKTOK_SCOPES);
  url.searchParams.set("redirect_uri", TIKTOK_REDIRECT_URI);
  url.searchParams.set("state", state);
  return url.toString();
}

// --- Chiffrement des jetons (AES-256-GCM, clé dérivée de ADMIN_SESSION_SECRET) ---

function encryptionKey(): Buffer {
  const secret = process.env.ADMIN_SESSION_SECRET;
  if (!secret) throw new Error("ADMIN_SESSION_SECRET is not configured");
  return Buffer.from(hkdfSync("sha256", secret, "beto-tiktok", "tiktok-token-v1", 32));
}

function encrypt(plain: string): string {
  const iv = randomBytes(12);
  const cipher = createCipheriv("aes-256-gcm", encryptionKey(), iv);
  const data = Buffer.concat([cipher.update(plain, "utf8"), cipher.final()]);
  return ["v1", iv.toString("base64url"), cipher.getAuthTag().toString("base64url"), data.toString("base64url")].join(".");
}

function decrypt(packed: string): string {
  const [version, iv, tag, data] = packed.split(".");
  if (version !== "v1" || !iv || !tag || !data) throw new Error("tiktok token: unknown format");
  const decipher = createDecipheriv("aes-256-gcm", encryptionKey(), Buffer.from(iv, "base64url"));
  decipher.setAuthTag(Buffer.from(tag, "base64url"));
  return Buffer.concat([decipher.update(Buffer.from(data, "base64url")), decipher.final()]).toString("utf8");
}

// --- Échanges avec TikTok ---

type TokenResponse = {
  access_token?: string;
  expires_in?: number;
  open_id?: string;
  refresh_token?: string;
  refresh_expires_in?: number;
  scope?: string;
  error?: string;
  error_description?: string;
  log_id?: string;
};

async function requestToken(params: Record<string, string>): Promise<Required<Pick<TokenResponse, "access_token" | "expires_in" | "refresh_token" | "refresh_expires_in">> & TokenResponse> {
  const { key, secret } = clientCredentials();
  const res = await fetch(TOKEN_URL, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded", "Cache-Control": "no-cache" },
    body: new URLSearchParams({ client_key: key, client_secret: secret, ...params }),
    cache: "no-store",
  });
  const json = (await res.json().catch(() => ({}))) as TokenResponse;
  if (!res.ok || json.error || !json.access_token || !json.refresh_token || !json.expires_in || !json.refresh_expires_in) {
    throw new Error(`tiktok token error: ${json.error || res.status} ${json.error_description || ""} ${json.log_id || ""}`.trim());
  }
  return json as Required<Pick<TokenResponse, "access_token" | "expires_in" | "refresh_token" | "refresh_expires_in">> & TokenResponse;
}

async function saveTokens(t: TokenResponse & { access_token: string; expires_in: number; refresh_token: string; refresh_expires_in: number }) {
  const now = Date.now();
  const { error } = await getSupabaseAdmin()
    .from("tiktok_auth")
    .upsert({
      id: "main",
      open_id: t.open_id ?? null,
      scope: t.scope ?? null,
      access_token_enc: encrypt(t.access_token),
      access_expires_at: new Date(now + t.expires_in * 1000).toISOString(),
      refresh_token_enc: encrypt(t.refresh_token),
      refresh_expires_at: new Date(now + t.refresh_expires_in * 1000).toISOString(),
      updated_at: new Date(now).toISOString(),
    });
  if (error) throw new Error(`tiktok_auth save error: ${error.message}`);
}

/** Échange le code reçu au retour de TikTok et garde les jetons (chiffrés). */
export async function connectWithCode(code: string): Promise<{ openId: string | null; scope: string | null }> {
  const t = await requestToken({ code, grant_type: "authorization_code", redirect_uri: TIKTOK_REDIRECT_URI });
  await saveTokens(t);
  return { openId: t.open_id ?? null, scope: t.scope ?? null };
}

/** Jeton d'accès valide (renouvelé au besoin avec le jeton de renouvellement, valide 1 an). */
export async function validAccessToken(): Promise<{ accessToken: string; openId: string | null; scope: string | null; expiresAt: string }> {
  const { data, error } = await getSupabaseAdmin().from("tiktok_auth").select("*").eq("id", "main").maybeSingle();
  if (error) throw new Error(`tiktok_auth read error: ${error.message}`);
  if (!data) throw new Error("TikTok n'est pas connecté : ouvrir /api/tiktok/connect");

  if (new Date(data.access_expires_at).getTime() - Date.now() > REFRESH_MARGIN_MS) {
    return { accessToken: decrypt(data.access_token_enc), openId: data.open_id, scope: data.scope, expiresAt: data.access_expires_at };
  }
  if (new Date(data.refresh_expires_at).getTime() <= Date.now()) {
    throw new Error("Connexion TikTok expirée : ouvrir /api/tiktok/connect");
  }
  const t = await requestToken({ grant_type: "refresh_token", refresh_token: decrypt(data.refresh_token_enc) });
  await saveTokens(t);
  return {
    accessToken: t.access_token,
    openId: t.open_id ?? data.open_id,
    scope: t.scope ?? data.scope,
    expiresAt: new Date(Date.now() + t.expires_in * 1000).toISOString(),
  };
}

/**
 * Accepte un code à usage unique d'agent : son empreinte sha256 doit avoir été
 * écrite dans `agent_nonces` (purpose « tiktok ») depuis moins de 10 minutes.
 * Le code est marqué utilisé dans la même requête, il ne sert qu'une fois.
 */
export async function consumeAgentNonce(nonce: string | null): Promise<boolean> {
  if (!nonce || nonce.length < 32 || nonce.length > 200) return false;
  const hash = createHash("sha256").update(nonce).digest("hex");
  const { data, error } = await getSupabaseAdmin()
    .from("agent_nonces")
    .update({ used_at: new Date().toISOString() })
    .eq("nonce_hash", hash)
    .eq("purpose", "tiktok")
    .is("used_at", null)
    .gt("created_at", new Date(Date.now() - NONCE_TTL_MS).toISOString())
    .select("nonce_hash");
  if (error) {
    console.error("agent_nonces error:", error);
    return false;
  }
  return (data?.length ?? 0) === 1;
}
