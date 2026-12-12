import { NextResponse, type NextRequest } from "next/server";
import { randomBytes } from "crypto";
import { getAdminSession, logActivity } from "@/lib/adminSession";
import { authorizeUrl, TIKTOK_STATE_COOKIE } from "@/lib/tiktok";

/**
 * Bouton « Connecter TikTok » : Rayane seulement (session admin du
 * propriétaire). Envoie vers la page d'autorisation de TikTok, avec un code
 * `state` gardé dans un témoin pour vérifier le retour (/api/tiktok/callback).
 */
export async function GET(request: NextRequest) {
  const session = await getAdminSession();
  if (!session || session.role !== "owner") {
    return NextResponse.redirect(new URL("/admin/login", request.url));
  }

  const state = randomBytes(24).toString("base64url");
  let target: string;
  try {
    target = authorizeUrl(state);
  } catch (error) {
    console.error("tiktok connect error:", error);
    return NextResponse.json({ error: "Clés TikTok absentes dans Vercel" }, { status: 500 });
  }
  await logActivity(session, "tiktok_connect_start");

  const response = NextResponse.redirect(target);
  response.cookies.set(TIKTOK_STATE_COOKIE, state, {
    httpOnly: true,
    secure: true,
    sameSite: "lax",
    path: "/api/tiktok",
    maxAge: 600,
  });
  return response;
}
