import { NextResponse, type NextRequest } from "next/server";
import { consumeAgentNonce, validAccessToken } from "@/lib/tiktok";

/**
 * Jeton d'accès TikTok pour l'agent vidéo (envoi de brouillons, chiffres).
 * En-tête `x-agent-nonce` : un code à usage unique dont l'agent a écrit
 * l'empreinte dans `agent_nonces` (voir src/lib/tiktok.ts). Rien d'autre
 * n'ouvre cette porte.
 */
export async function POST(request: NextRequest) {
  const ok = await consumeAgentNonce(request.headers.get("x-agent-nonce"));
  if (!ok) return NextResponse.json({ error: "Non autorisé" }, { status: 401 });

  try {
    const t = await validAccessToken();
    return NextResponse.json(
      { access_token: t.accessToken, open_id: t.openId, scope: t.scope, expires_at: t.expiresAt },
      { headers: { "Cache-Control": "no-store" } }
    );
  } catch (error) {
    console.error("tiktok token error:", error);
    return NextResponse.json({ error: error instanceof Error ? error.message : "Erreur TikTok" }, { status: 502 });
  }
}
