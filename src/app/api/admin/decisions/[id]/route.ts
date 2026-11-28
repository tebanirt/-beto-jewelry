import { NextResponse } from "next/server";
import { getSupabaseAdmin } from "@/lib/supabase";
import { getAdminSession, logActivity } from "@/lib/adminSession";

/**
 * Répondre à une décision de la liste « À décider par Rayane » (charte
 * d'autonomie, 28 nov. 2026) : un choix proposé, une réponse libre, ou
 * l'annulation d'une question qui n'a plus lieu d'être.
 */
export async function PATCH(request: Request, ctx: RouteContext<"/api/admin/decisions/[id]">) {
  const session = await getAdminSession();
  if (!session) return NextResponse.json({ error: "Non autorisé" }, { status: 401 });

  const { id } = await ctx.params;
  const body = (await request.json().catch(() => ({}))) as { reponse?: unknown; annuler?: unknown };

  const cancel = body.annuler === true;
  const reponse = typeof body.reponse === "string" ? body.reponse.trim() : "";
  if (!cancel && (reponse.length === 0 || reponse.length > 1000)) {
    return NextResponse.json({ error: "Réponse vide ou trop longue" }, { status: 400 });
  }

  const { data, error } = await getSupabaseAdmin()
    .from("decisions")
    .update({
      statut: cancel ? "annulee" : "repondue",
      reponse: cancel ? reponse || "Annulée" : reponse,
      repondu_par: session.name,
      repondu_at: new Date().toISOString(),
    })
    .eq("id", id)
    .eq("statut", "ouverte")
    .select("id")
    .maybeSingle();

  if (error) {
    console.error("decisions update error:", error);
    return NextResponse.json({ error: "Erreur serveur" }, { status: 500 });
  }
  if (!data) return NextResponse.json({ error: "Décision introuvable ou déjà répondue" }, { status: 409 });

  await logActivity(session, cancel ? "decision_cancelled" : "decision_answered", { type: "decision", id }, cancel ? undefined : reponse);
  return NextResponse.json({ ok: true });
}
