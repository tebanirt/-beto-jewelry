import { NextResponse } from "next/server";
import { getAdminSession } from "@/lib/adminSession";
import { getSupabaseAdmin } from "@/lib/supabase";
import { validerJour, type JourEnregistre } from "@/lib/entrainement/logique";

/**
 * Section Perso de Rayane : soirées d'entraînement (table `entrainements`,
 * service role seulement). Réservé au propriétaire, jamais à Lauren.
 * Tant que la table n'existe pas, la réponse dit `disponible: false` et le
 * téléphone garde tout lui-même ; l'envoi reprend dès que la table est créée.
 */

const TABLE = "entrainements";
const COLONNES = "jour, seance, mode_banc, faits, poids, termine_at, updated_at";
/** Assez pour « Dernière fois » et l'historique, sans tout relire à chaque visite. */
const JOURS_RELUS = 400;

function tableAbsente(error: { code?: string; message?: string }) {
  return error.code === "42P01" || error.code === "PGRST205" || /could not find the table|does not exist/i.test(error.message ?? "");
}

async function refus() {
  const session = await getAdminSession();
  if (!session) return NextResponse.json({ error: "Non autorisé" }, { status: 401 });
  if (session.role !== "owner") return NextResponse.json({ error: "Section réservée au propriétaire" }, { status: 403 });
  return null;
}

function base() {
  try {
    return getSupabaseAdmin();
  } catch (err) {
    console.error("entrainements: Supabase non configuré:", err);
    return null;
  }
}

export async function GET() {
  const interdit = await refus();
  if (interdit) return interdit;

  const supabase = base();
  if (!supabase) return NextResponse.json({ disponible: false, jours: [] });

  const depuis = new Date(Date.now() - JOURS_RELUS * 86_400_000).toISOString().slice(0, 10);
  const { data, error } = await supabase.from(TABLE).select(COLONNES).gte("jour", depuis).order("jour", { ascending: false });
  if (error) {
    if (tableAbsente(error)) return NextResponse.json({ disponible: false, jours: [] });
    console.error("entrainements select error:", error);
    return NextResponse.json({ error: "Lecture impossible" }, { status: 500 });
  }
  return NextResponse.json({ disponible: true, jours: (data ?? []) as JourEnregistre[] });
}

export async function PUT(request: Request) {
  const interdit = await refus();
  if (interdit) return interdit;

  const body = (await request.json().catch(() => null)) as { jours?: unknown } | null;
  if (!body || !Array.isArray(body.jours) || body.jours.length === 0 || body.jours.length > 60) {
    return NextResponse.json({ error: "Rien à enregistrer" }, { status: 400 });
  }
  const jours = body.jours.map(validerJour);
  if (jours.some((j) => j === null)) return NextResponse.json({ error: "Données invalides" }, { status: 400 });

  const supabase = base();
  if (!supabase) return NextResponse.json({ disponible: false }, { status: 503 });

  const { error } = await supabase.from(TABLE).upsert(jours as JourEnregistre[], { onConflict: "jour" });
  if (error) {
    if (tableAbsente(error)) return NextResponse.json({ disponible: false }, { status: 503 });
    console.error("entrainements upsert error:", error);
    return NextResponse.json({ error: "Enregistrement impossible" }, { status: 500 });
  }
  return NextResponse.json({ ok: true, disponible: true });
}
