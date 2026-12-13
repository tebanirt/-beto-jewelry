import { NextResponse, type NextRequest } from "next/server";
import { timingSafeEqual } from "crypto";
import { getAdminSession, logActivity } from "@/lib/adminSession";
import { escapeHtml } from "@/lib/escapeHtml";
import { connectWithCode, TIKTOK_STATE_COOKIE } from "@/lib/tiktok";

function page(title: string, message: string, status = 200) {
  const html = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${escapeHtml(title)}</title></head><body style="font-family:system-ui,sans-serif;max-width:32rem;margin:4rem auto;padding:0 1rem;line-height:1.5"><h1 style="font-size:1.4rem">${escapeHtml(title)}</h1><p>${escapeHtml(message)}</p><p><a href="/admin/clients">Retour au tableau de bord</a></p></body></html>`;
  const response = new NextResponse(html, {
    status,
    headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" },
  });
  response.cookies.set(TIKTOK_STATE_COOKIE, "", { httpOnly: true, secure: true, sameSite: "lax", path: "/api/tiktok", maxAge: 0 });
  return response;
}

function sameState(a: string | null | undefined, b: string | null | undefined): boolean {
  if (!a || !b) return false;
  const x = Buffer.from(a);
  const y = Buffer.from(b);
  return x.length === y.length && timingSafeEqual(x, y);
}

/** Retour de TikTok après « Autoriser » : vérifie le `state`, échange le code et garde les jetons. */
export async function GET(request: NextRequest) {
  const session = await getAdminSession();
  if (!session || session.role !== "owner") {
    return NextResponse.redirect(new URL("/admin/login", request.url));
  }

  const q = request.nextUrl.searchParams;
  if (q.get("error")) {
    await logActivity(session, "tiktok_connect_refused", undefined, q.get("error") ?? undefined);
    return page("TikTok non connecté", `TikTok a répondu : ${q.get("error_description") || q.get("error")}.`, 400);
  }
  if (!sameState(q.get("state"), request.cookies.get(TIKTOK_STATE_COOKIE)?.value)) {
    return page("TikTok non connecté", "Le lien a expiré ou ne vient pas de ce site. Recommence à partir de /api/tiktok/connect.", 400);
  }
  const code = q.get("code");
  if (!code) return page("TikTok non connecté", "TikTok n'a pas renvoyé de code.", 400);

  try {
    const { scope } = await connectWithCode(code);
    await logActivity(session, "tiktok_connected", undefined, scope ?? undefined);
    return page("TikTok connecté", `C'est fait. Permissions reçues : ${scope || "inconnues"}. Tu peux fermer cette page.`);
  } catch (error) {
    console.error("tiktok callback error:", error);
    return page("TikTok non connecté", "L'échange avec TikTok a échoué. Réessaie dans quelques minutes.", 502);
  }
}
