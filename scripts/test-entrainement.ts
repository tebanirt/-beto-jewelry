/**
 * Tests de l'« Entraînement du soir » (section Perso) : séance du jour,
 * remise à zéro quotidienne, cochage, mode banc, historique, poids,
 * validation serveur et fusion téléphone ↔ base de données.
 *
 *   npx tsx scripts/test-entrainement.ts
 */
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import path from "node:path";
import { AVEC_BANC, CRANS_HALTERE, PROGRAMME, TOUS_LES_EXERCICES } from "../src/lib/entrainement/programme";
import {
  basculerExercice,
  changerModeBanc,
  cranSuivant,
  cransVoisins,
  dernierPoids,
  exercicesDeLaSeance,
  fusionnerJours,
  historique,
  jourEntrainement,
  lirePoids,
  marquerEnvoyes,
  noterPoids,
  nouveauJour,
  poidsMax,
  progression,
  seanceDuJour,
  validerJour,
  type JourEnregistre,
  type JourLocal,
} from "../src/lib/entrainement/logique";

let reussis = 0;
function test(nom: string, f: () => void) {
  f();
  reussis++;
  console.log(`  ✓ ${nom}`);
}
const ids = (liste: { id: string }[]) => liste.map((e) => e.id);
const t = (iso: string) => new Date(iso);

console.log("Jour et séance");
test("mardi soir à Montréal = Pull", () => {
  const j = jourEntrainement(t("2026-12-08T23:30:00-05:00"));
  assert.equal(j.jour, "2026-12-08");
  assert.equal(seanceDuJour(j.jourSemaine), "pull");
});
test("après minuit et avant 4 h : toujours la séance de la veille", () => {
  assert.equal(jourEntrainement(t("2026-12-09T01:30:00-05:00")).jour, "2026-12-08");
  assert.equal(jourEntrainement(t("2026-12-09T03:59:00-05:00")).jour, "2026-12-08");
});
test("à 4 h, nouveau jour (mercredi = Legs)", () => {
  const j = jourEntrainement(t("2026-12-09T04:00:00-05:00"));
  assert.equal(j.jour, "2026-12-09");
  assert.equal(seanceDuJour(j.jourSemaine), "legs");
});
test("la semaine complète : Push, Pull, Legs, Push, Pull, Legs, Repos", () => {
  const semaine = ["2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18", "2026-12-19", "2026-12-20"].map((d) =>
    seanceDuJour(jourEntrainement(t(`${d}T19:00:00-05:00`)).jourSemaine)
  );
  assert.deepEqual(semaine, ["push", "pull", "legs", "push", "pull", "legs", null]);
});
test("heure d'été : lundi 6 juillet 2026 au soir = Push", () => {
  assert.equal(seanceDuJour(jourEntrainement(t("2026-07-06T20:00:00-04:00")).jourSemaine), "push");
});

console.log("Mode banc");
test("Push sans banc : les 6 exercices dans l'ordre", () => {
  assert.deepEqual(ids(exercicesDeLaSeance("push", false)), [
    "floor-press",
    "developpe-militaire",
    "pompes-halteres",
    "elevations-laterales",
    "ecarte-sol",
    "extension-triceps",
  ]);
});
test("Push avec banc : développé couché + incliné, écarté incliné", () => {
  assert.deepEqual(ids(exercicesDeLaSeance("push", true)), [
    "developpe-couche",
    "developpe-incline",
    "developpe-militaire",
    "pompes-halteres",
    "elevations-laterales",
    "ecarte-incline",
    "extension-triceps",
  ]);
});
test("Pull avec banc : rowing sur le banc, curl incliné", () => {
  const liste = ids(exercicesDeLaSeance("pull", true));
  assert.equal(liste[0], "rowing-un-bras-banc");
  assert.equal(liste[liste.length - 1], "curl-incline");
  assert.equal(liste.length, 7);
  assert.ok(!liste.includes("rowing-un-bras") && !liste.includes("curl"));
});
test("Legs avec banc : hip thrust juste après le soulevé de terre roumain", () => {
  const liste = ids(exercicesDeLaSeance("legs", true));
  assert.equal(liste.length, 8);
  assert.equal(liste[liste.indexOf("souleve-roumain") + 1], "hip-thrust");
  assert.equal(exercicesDeLaSeance("legs", false).length, 7);
});

console.log("Cochage et fin de séance");
const push = exercicesDeLaSeance("push", false);
const maintenant = t("2026-12-07T19:00:00-05:00");
test("cocher puis décocher un exercice", () => {
  let r = nouveauJour("2026-12-07", "push", false, maintenant);
  r = basculerExercice(r, "floor-press", push, maintenant);
  assert.deepEqual(r.faits, ["floor-press"]);
  assert.deepEqual(progression(r, push), { faits: 1, total: 6, termine: false });
  r = basculerExercice(r, "floor-press", push, maintenant);
  assert.deepEqual(r.faits, []);
});
test("tout coché : séance terminée, date de fin gardée ; un décoché l'efface", () => {
  let r = nouveauJour("2026-12-07", "push", false, maintenant);
  for (const e of push) r = basculerExercice(r, e.id, push, maintenant);
  assert.equal(progression(r, push).termine, true);
  assert.equal(r.termine_at, maintenant.toISOString());
  r = basculerExercice(r, "ecarte-sol", push, t("2026-12-07T20:00:00-05:00"));
  assert.equal(r.termine_at, null);
});
test("passer au mode banc en pleine séance recalcule la fin", () => {
  let r = nouveauJour("2026-12-07", "push", false, maintenant);
  for (const e of push) r = basculerExercice(r, e.id, push, maintenant);
  r = changerModeBanc(r, true, maintenant);
  assert.equal(r.mode_banc, true);
  assert.equal(r.termine_at, null);
  assert.equal(progression(r, exercicesDeLaSeance("push", true)).faits, 4);
});

console.log("Remise à zéro quotidienne");
test("le lendemain, aucune case cochée (la veille reste dans l'historique)", () => {
  let hier = nouveauJour("2026-12-07", "push", false, maintenant);
  for (const e of push) hier = basculerExercice(hier, e.id, push, maintenant);
  const jours: Record<string, JourEnregistre> = { [hier.jour]: hier };
  const { jour, jourSemaine } = jourEntrainement(t("2026-12-08T19:00:00-05:00"));
  const pull = exercicesDeLaSeance(seanceDuJour(jourSemaine)!, false);
  assert.equal(jours[jour], undefined);
  assert.deepEqual(progression(jours[jour], pull), { faits: 0, total: 7, termine: false });
  assert.equal(historique(Object.values(jours), jour).length, 1);
});

console.log("Poids et historique");
const jourAvec = (jour: string, seance: JourEnregistre["seance"], poids: Record<string, number>, faits: string[] = []): JourEnregistre => ({
  jour,
  seance,
  mode_banc: false,
  faits,
  poids,
  termine_at: null,
  updated_at: `${jour}T23:00:00.000Z`,
});
const jours = [
  jourAvec("2026-12-01", "push", { "floor-press": 35 }, ["floor-press"]),
  jourAvec("2026-12-03", "push", {}, []),
  jourAvec("2026-12-04", "push", { "floor-press": 37.5, "developpe-militaire": 25 }, ["floor-press"]),
  jourAvec("2026-12-08", "push", { "floor-press": 40 }, ["floor-press"]),
];
test("« Dernière fois » = le poids le plus récent avant aujourd'hui", () => {
  assert.deepEqual(dernierPoids(jours, "floor-press", "2026-12-08"), { poids: 37.5, jour: "2026-12-04" });
  assert.deepEqual(dernierPoids(jours, "floor-press", "2026-12-04"), { poids: 35, jour: "2026-12-01" });
  assert.equal(dernierPoids(jours, "floor-press", "2026-12-01"), null);
  assert.equal(dernierPoids(jours, "shrugs", "2026-12-08"), null);
});
test("historique : soirées passées non vides, la plus récente d'abord", () => {
  assert.deepEqual(
    historique(jours, "2026-12-08").map((j) => j.jour),
    ["2026-12-04", "2026-12-01"]
  );
});
test("lecture des poids tapés", () => {
  assert.equal(lirePoids("32,5"), 32.5);
  assert.equal(lirePoids("35 lb"), 35);
  assert.equal(lirePoids(" 52.5 "), 52.5);
  assert.equal(lirePoids(""), null);
  assert.equal(lirePoids("abc"), undefined);
  assert.equal(lirePoids("0"), undefined);
  assert.equal(lirePoids("600"), undefined);
  assert.equal(lirePoids("32,"), undefined);
});
test("haltères IMFIT : 15 crans, max 52,5 lb, refus au-delà", () => {
  assert.equal(CRANS_HALTERE.length, 15);
  assert.equal(poidsMax(CRANS_HALTERE), 52.5);
  assert.equal(lirePoids("52,5", 52.5), 52.5);
  assert.equal(lirePoids("55", 52.5), undefined);
  assert.equal(lirePoids("55"), 55); // le serveur, lui, garde la limite large
});

test("cran suivant : +2,5 lb jusqu'à 25, puis +5, rien après 52,5", () => {
  assert.equal(cranSuivant(5, CRANS_HALTERE), 7.5);
  assert.equal(cranSuivant(22.5, CRANS_HALTERE), 25);
  assert.equal(cranSuivant(25, CRANS_HALTERE), 30);
  assert.equal(cranSuivant(45, CRANS_HALTERE), 50);
  assert.equal(cranSuivant(50, CRANS_HALTERE), 52.5);
  assert.equal(cranSuivant(52.5, CRANS_HALTERE), null);
});

test("poids absent du cadran : les deux crans voisins", () => {
  assert.equal(cransVoisins(35, CRANS_HALTERE), null);
  assert.deepEqual(cransVoisins(27.5, CRANS_HALTERE), { dessous: 25, dessus: 30 });
  assert.deepEqual(cransVoisins(3, CRANS_HALTERE), { dessous: null, dessus: 5 });
});

test("noter puis effacer un poids", () => {
  let r = nouveauJour("2026-12-07", "push", false, maintenant);
  r = noterPoids(r, "floor-press", 35, maintenant);
  assert.deepEqual(r.poids, { "floor-press": 35 });
  r = noterPoids(r, "floor-press", null, maintenant);
  assert.deepEqual(r.poids, {});
});

console.log("Validation côté serveur");
const valide = jourAvec("2026-12-07", "push", { "floor-press": 35 }, ["floor-press", "floor-press"]);
test("une soirée correcte passe (doublons retirés)", () => {
  assert.deepEqual(validerJour(valide)?.faits, ["floor-press"]);
});
test("tout ce qui cloche est refusé", () => {
  assert.equal(validerJour({ ...valide, jour: "2026-13-45" }), null);
  assert.equal(validerJour({ ...valide, jour: "hier" }), null);
  assert.equal(validerJour({ ...valide, seance: "cardio" }), null);
  assert.equal(validerJour({ ...valide, faits: ["exercice-inconnu"] }), null);
  assert.equal(validerJour({ ...valide, poids: { "floor-press": -5 } }), null);
  assert.equal(validerJour({ ...valide, poids: { "floor-press": "35" } }), null);
  assert.equal(validerJour({ ...valide, mode_banc: "oui" }), null);
  assert.equal(validerJour({ ...valide, updated_at: "pas une date" }), null);
  assert.equal(validerJour(null), null);
});

console.log("Téléphone ↔ base de données");
test("la base plus récente remplace le téléphone ; une modif hors ligne plus récente est gardée", () => {
  const local: Record<string, JourLocal> = {
    "2026-12-07": { ...jourAvec("2026-12-07", "push", {}), updated_at: "2026-12-08T00:10:00.000Z", aEnvoyer: true },
    "2026-12-04": { ...jourAvec("2026-12-04", "push", {}), updated_at: "2026-12-05T00:00:00.000Z", aEnvoyer: true },
    "2026-12-01": { ...jourAvec("2026-12-01", "push", {}), aEnvoyer: false },
  };
  const serveur = [
    { ...jourAvec("2026-12-07", "push", { "floor-press": 30 }), updated_at: "2026-12-08T00:05:00+00:00" },
    { ...jourAvec("2026-12-04", "push", { "floor-press": 37.5 }), updated_at: "2026-12-05T01:00:00+00:00" },
    jourAvec("2026-12-01", "push", { "floor-press": 35 }),
  ];
  const r = fusionnerJours(local, serveur);
  assert.equal(r["2026-12-07"].aEnvoyer, true, "modif hors ligne plus récente gardée");
  assert.deepEqual(r["2026-12-07"].poids, {});
  assert.deepEqual(r["2026-12-04"].poids, { "floor-press": 37.5 }, "la base est plus récente");
  assert.ok(!r["2026-12-04"].aEnvoyer);
  assert.deepEqual(r["2026-12-01"].poids, { "floor-press": 35 });
});
test("même moment écrit « Z » ou « +00:00 » : la base gagne, plus rien à envoyer", () => {
  const local = { "2026-12-07": { ...jourAvec("2026-12-07", "push", {}), updated_at: "2026-12-08T00:05:00.000Z", aEnvoyer: true } };
  const r = fusionnerJours(local, [{ ...jourAvec("2026-12-07", "push", {}), updated_at: "2026-12-08T00:05:00+00:00" }]);
  assert.ok(!r["2026-12-07"].aEnvoyer);
});
test("après l'envoi, seule une soirée inchangée est marquée à jour", () => {
  const envoye = jourAvec("2026-12-07", "push", { "floor-press": 35 });
  const local: Record<string, JourLocal> = {
    "2026-12-07": { ...envoye, aEnvoyer: true },
    "2026-12-08": { ...jourAvec("2026-12-08", "pull", {}), updated_at: "2026-12-09T00:00:00.000Z", aEnvoyer: true },
  };
  const modifieEntreTemps = { ...jourAvec("2026-12-08", "pull", {}), updated_at: "2026-12-08T23:59:00.000Z" };
  const r = marquerEnvoyes(local, [envoye, modifieEntreTemps]);
  assert.equal(r["2026-12-07"].aEnvoyer, false);
  assert.equal(r["2026-12-08"].aEnvoyer, true);
});

console.log("Données du programme");
test("identifiants uniques et images présentes dans public/", () => {
  const vus = new Set<string>();
  for (const e of TOUS_LES_EXERCICES) {
    assert.ok(!vus.has(e.id), `identifiant en double : ${e.id}`);
    vus.add(e.id);
    for (const src of [e.image.depart, e.image.arrivee]) {
      if (src) assert.ok(existsSync(path.join(process.cwd(), "public", src)), `image manquante : ${src}`);
    }
    assert.ok(e.conseils.length >= 2 && e.conseils.length <= 3, `${e.id} : 2 ou 3 conseils`);
  }
});
test("chaque ajout du mode banc suit un exercice qui existe", () => {
  for (const a of AVEC_BANC.ajouts) assert.ok(ids(exercicesDeLaSeance(a.seance, true)).includes(a.apres), a.apres);
  assert.equal(Object.keys(PROGRAMME).length, 3);
});

console.log(`\n${reussis} tests réussis.`);
