/**
 * Logique de l'« Entraînement du soir », sans interface : séance du jour,
 * remise à zéro quotidienne, mode banc, historique des poids, validation des
 * données envoyées au serveur et fusion téléphone ↔ base de données.
 * Testée par scripts/test-entrainement.ts.
 */

import { AVEC_BANC, PROGRAMME, SEMAINE, TOUS_LES_EXERCICES, type Exercice, type SeanceId } from "./programme";

export const FUSEAU = "America/Toronto";
/** Le jour d'entraînement change à 4 h du matin : une séance commencée à 23 h 30 n'est pas effacée à minuit. */
export const HEURE_BASCULE = 4;
export const POIDS_MAX_LB = 500;

/** Une soirée telle qu'elle est gardée (téléphone et table Supabase `entrainements`). */
export type JourEnregistre = {
  /** AAAA-MM-JJ, jour d'entraînement à Montréal. */
  jour: string;
  seance: SeanceId;
  mode_banc: boolean;
  /** Identifiants des exercices cochés. */
  faits: string[];
  /** Poids noté par exercice, en lb. */
  poids: Record<string, number>;
  /** Moment où tout a été coché, sinon null. */
  termine_at: string | null;
  updated_at: string;
};

/** Sur le téléphone : `aEnvoyer` tant que la base de données n'a pas reçu la dernière version. */
export type JourLocal = JourEnregistre & { aEnvoyer?: boolean };

const IDS_CONNUS = new Set(TOUS_LES_EXERCICES.map((e) => e.id));
const NOMS = new Map(TOUS_LES_EXERCICES.map((e) => [e.id, e.nom]));
const SEANCES = new Set<SeanceId>(["push", "pull", "legs"]);

/* ---------- Jour et séance ---------- */

/** Jour d'entraînement (AAAA-MM-JJ) et jour de la semaine (0 = dimanche) à Montréal. */
export function jourEntrainement(maintenant: Date): { jour: string; jourSemaine: number } {
  const decale = new Date(maintenant.getTime() - HEURE_BASCULE * 3_600_000);
  const parties = new Intl.DateTimeFormat("en-CA", { timeZone: FUSEAU, year: "numeric", month: "2-digit", day: "2-digit" }).formatToParts(decale);
  const valeur = (type: string) => parties.find((p) => p.type === type)?.value ?? "";
  const jour = `${valeur("year")}-${valeur("month")}-${valeur("day")}`;
  return { jour, jourSemaine: new Date(`${jour}T12:00:00Z`).getUTCDay() };
}

export function seanceDuJour(jourSemaine: number): SeanceId | null {
  return SEMAINE[jourSemaine] ?? null;
}

/** La prochaine séance après un jour donné (pour le dimanche : « Demain : Push »). */
export function prochaineSeance(jourSemaine: number): { dans: number; seance: SeanceId } {
  for (let dans = 1; dans <= 7; dans++) {
    const seance = SEMAINE[(jourSemaine + dans) % 7];
    if (seance) return { dans, seance };
  }
  return { dans: 1, seance: "push" };
}

/** Exercices de la séance, avec les remplacements et les ajouts du mode banc. */
export function exercicesDeLaSeance(seance: SeanceId, modeBanc: boolean): Exercice[] {
  let liste = PROGRAMME[seance].exercices;
  if (!modeBanc) return liste;
  liste = liste.map((e) => AVEC_BANC.remplacements[e.id] ?? e);
  for (const ajout of AVEC_BANC.ajouts) {
    if (ajout.seance !== seance) continue;
    const i = liste.findIndex((e) => e.id === ajout.apres);
    liste = i === -1 ? [...liste, ajout.exercice] : [...liste.slice(0, i + 1), ajout.exercice, ...liste.slice(i + 1)];
  }
  return liste;
}

export function nomExercice(id: string): string {
  return NOMS.get(id) ?? id;
}

/* ---------- Une soirée ---------- */

export function nouveauJour(jour: string, seance: SeanceId, modeBanc: boolean, maintenant: Date): JourEnregistre {
  return { jour, seance, mode_banc: modeBanc, faits: [], poids: {}, termine_at: null, updated_at: maintenant.toISOString() };
}

export function progression(rec: Pick<JourEnregistre, "faits"> | undefined, exercices: Exercice[]) {
  const faits = exercices.filter((e) => rec?.faits.includes(e.id)).length;
  return { faits, total: exercices.length, termine: exercices.length > 0 && faits === exercices.length };
}

/** Garde la date de fin si tout est coché (la première fois seulement), l'efface sinon. */
function avecFin(rec: JourEnregistre, exercices: Exercice[], maintenant: Date): JourEnregistre {
  const termine = progression(rec, exercices).termine;
  return { ...rec, termine_at: termine ? rec.termine_at ?? maintenant.toISOString() : null };
}

export function basculerExercice(rec: JourEnregistre, id: string, exercices: Exercice[], maintenant: Date): JourEnregistre {
  const faits = rec.faits.includes(id) ? rec.faits.filter((f) => f !== id) : [...rec.faits, id];
  return avecFin({ ...rec, faits, updated_at: maintenant.toISOString() }, exercices, maintenant);
}

export function noterPoids(rec: JourEnregistre, id: string, poids: number | null, maintenant: Date): JourEnregistre {
  const suivant = { ...rec.poids };
  if (poids === null) delete suivant[id];
  else suivant[id] = poids;
  return { ...rec, poids: suivant, updated_at: maintenant.toISOString() };
}

export function changerModeBanc(rec: JourEnregistre, modeBanc: boolean, maintenant: Date): JourEnregistre {
  const suivant = { ...rec, mode_banc: modeBanc, updated_at: maintenant.toISOString() };
  return avecFin(suivant, exercicesDeLaSeance(rec.seance, modeBanc), maintenant);
}

/* ---------- Poids ---------- */

/**
 * « 22,5 », « 22.5 », « 25 lb » → 22.5 ; vide → null ; autre chose → undefined (invalide).
 * `max` : le serveur accepte jusqu'à 500 lb ; la page passe le plus lourd cran des haltères.
 */
export function lirePoids(texte: string, max: number = POIDS_MAX_LB): number | null | undefined {
  const propre = texte.trim().toLowerCase().replace(/\s*(lb|lbs)$/, "").replace(",", ".");
  if (propre === "") return null;
  if (!/^\d+(\.\d+)?$/.test(propre)) return undefined;
  const n = Math.round(Number(propre) * 10) / 10;
  return n > 0 && n <= max ? n : undefined;
}

/** Le plus lourd cran des haltères. */
export function poidsMax(crans: readonly number[]): number {
  return crans[crans.length - 1];
}

/** Le cran juste au-dessus de ce poids, ou null si c'est déjà le maximum. */
export function cranSuivant(poids: number, crans: readonly number[]): number | null {
  return crans.find((c) => c > poids) ?? null;
}

/** Les deux crans qui encadrent un poids absent du cadran (ex. 27,5 → 25 et 30). */
export function cransVoisins(poids: number, crans: readonly number[]): { dessous: number | null; dessus: number | null } | null {
  if (crans.includes(poids)) return null;
  const dessous = [...crans].reverse().find((c) => c < poids) ?? null;
  return { dessous, dessus: cranSuivant(poids, crans) };
}

export function formatPoids(n: number): string {
  return n.toLocaleString("fr-CA", { maximumFractionDigits: 1 });
}

/** Le poids le plus récent noté pour cet exercice avant le jour donné. */
export function dernierPoids(jours: JourEnregistre[], id: string, avant: string): { poids: number; jour: string } | null {
  let meilleur: { poids: number; jour: string } | null = null;
  for (const j of jours) {
    const p = j.poids[id];
    if (j.jour >= avant || typeof p !== "number" || !Number.isFinite(p)) continue;
    if (!meilleur || j.jour > meilleur.jour) meilleur = { poids: p, jour: j.jour };
  }
  return meilleur;
}

/* ---------- Historique ---------- */

/** Soirées passées où quelque chose a été coché ou noté, la plus récente d'abord. */
export function historique(jours: JourEnregistre[], avant: string): JourEnregistre[] {
  return jours
    .filter((j) => j.jour < avant && (j.faits.length > 0 || Object.keys(j.poids).length > 0))
    .sort((a, b) => (a.jour < b.jour ? 1 : -1));
}

/** « mardi 8 décembre » (ou « mar. 8 déc. » en court). */
export function formatJour(jour: string, court = false): string {
  return new Date(`${jour}T12:00:00Z`).toLocaleDateString("fr-CA", {
    timeZone: "UTC",
    weekday: court ? "short" : "long",
    day: "numeric",
    month: court ? "short" : "long",
  });
}

/* ---------- Serveur : validation ---------- */

const RE_JOUR = /^\d{4}-\d{2}-\d{2}$/;

function dateIso(v: unknown): v is string {
  return typeof v === "string" && v.length <= 40 && Number.isFinite(Date.parse(v));
}

/** Une soirée reçue du navigateur, vérifiée champ par champ ; null si quoi que ce soit cloche. */
export function validerJour(v: unknown): JourEnregistre | null {
  if (!v || typeof v !== "object") return null;
  const o = v as Record<string, unknown>;
  if (typeof o.jour !== "string" || !RE_JOUR.test(o.jour) || !Number.isFinite(Date.parse(`${o.jour}T12:00:00Z`))) return null;
  if (typeof o.seance !== "string" || !SEANCES.has(o.seance as SeanceId)) return null;
  if (typeof o.mode_banc !== "boolean") return null;
  if (!Array.isArray(o.faits) || o.faits.length > 20 || !o.faits.every((f) => typeof f === "string" && IDS_CONNUS.has(f))) return null;
  if (!o.poids || typeof o.poids !== "object" || Array.isArray(o.poids)) return null;
  const poids: Record<string, number> = {};
  for (const [id, p] of Object.entries(o.poids as Record<string, unknown>)) {
    if (!IDS_CONNUS.has(id) || typeof p !== "number" || !Number.isFinite(p) || p <= 0 || p > POIDS_MAX_LB) return null;
    poids[id] = p;
  }
  if (o.termine_at !== null && !dateIso(o.termine_at)) return null;
  if (!dateIso(o.updated_at)) return null;
  return {
    jour: o.jour,
    seance: o.seance as SeanceId,
    mode_banc: o.mode_banc,
    faits: [...new Set(o.faits as string[])],
    poids,
    termine_at: o.termine_at as string | null,
    updated_at: o.updated_at,
  };
}

/* ---------- Téléphone ↔ base de données ---------- */

/**
 * Fusionne ce que le téléphone garde avec ce que la base de données renvoie.
 * La version la plus récente gagne ; une modification faite hors ligne reste
 * marquée « à envoyer » tant que la base n'a pas reçu plus récent.
 */
export function fusionnerJours(local: Record<string, JourLocal>, serveur: JourEnregistre[]): Record<string, JourLocal> {
  const resultat: Record<string, JourLocal> = { ...local };
  for (const s of serveur) {
    const l = local[s.jour];
    // Dates comparées comme des moments : la base écrit « +00:00 », le navigateur « Z ».
    if (l?.aEnvoyer && Date.parse(l.updated_at) > Date.parse(s.updated_at)) continue;
    resultat[s.jour] = { ...s };
  }
  return resultat;
}

/** Après un envoi réussi : seules les soirées qui n'ont pas changé depuis l'envoi sont marquées à jour. */
export function marquerEnvoyes(local: Record<string, JourLocal>, envoyes: JourEnregistre[]): Record<string, JourLocal> {
  const resultat = { ...local };
  for (const e of envoyes) {
    const l = resultat[e.jour];
    if (l && l.updated_at === e.updated_at) resultat[e.jour] = { ...l, aEnvoyer: false };
  }
  return resultat;
}

export function sansDrapeau(j: JourLocal): JourEnregistre {
  return { jour: j.jour, seance: j.seance, mode_banc: j.mode_banc, faits: j.faits, poids: j.poids, termine_at: j.termine_at, updated_at: j.updated_at };
}
