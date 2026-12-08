"use client";

import { useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore } from "react";
import Image from "next/image";
import { Check, X } from "lucide-react";
import { CRANS_HALTERE, ECHAUFFEMENT, PROGRAMME, REGLE_PROGRESSION, type Exercice, type ImageExercice } from "@/lib/entrainement/programme";
import {
  basculerExercice,
  changerModeBanc,
  cranSuivant,
  cransVoisins,
  dernierPoids,
  exercicesDeLaSeance,
  formatJour,
  formatPoids,
  fusionnerJours,
  historique,
  jourEntrainement,
  lirePoids,
  marquerEnvoyes,
  nomExercice,
  noterPoids,
  nouveauJour,
  poidsMax,
  prochaineSeance,
  progression,
  sansDrapeau,
  seanceDuJour,
  validerJour,
  type JourEnregistre,
  type JourLocal,
} from "@/lib/entrainement/logique";

/**
 * Entraînement du soir : la séance du jour, cochée exercice par exercice.
 * Tout est gardé d'abord sur le téléphone (ça marche même sans réseau au gym),
 * puis envoyé à la base de données dès qu'elle répond.
 */

const API = "/api/admin/perso/entrainement";
/** Le plus lourd cran des haltères (52,5 lb) : au-delà, le poids est refusé. */
const MAX_HALTERE = poidsMax(CRANS_HALTERE);
const CLE = "beto-perso-entrainement";

type Memoire = { version: 1; modeBanc: boolean; jours: Record<string, JourLocal> };
type Etat = "chargement" | "enregistre" | "envoi" | "horsLigne" | "localSeulement" | "erreur";

const TEXTE_ETAT: Record<Etat, string> = {
  chargement: "Chargement…",
  enregistre: "Enregistré",
  envoi: "Enregistrement…",
  horsLigne: "Hors ligne : gardé sur ce téléphone, envoyé au retour du réseau",
  localSeulement: "Gardé sur ce téléphone (sauvegarde en ligne pas encore activée)",
  erreur: "Pas encore envoyé : gardé sur ce téléphone, nouvel essai automatique",
};

/* ---------- Mémoire du téléphone ---------- */

function lireMemoire(): { memoire: Memoire; existait: boolean } {
  const vide: Memoire = { version: 1, modeBanc: false, jours: {} };
  try {
    const brut = window.localStorage.getItem(CLE);
    if (!brut) return { memoire: vide, existait: false };
    const lu = JSON.parse(brut) as Partial<Memoire>;
    const jours: Record<string, JourLocal> = {};
    for (const j of Object.values(lu.jours ?? {})) {
      const ok = validerJour(j);
      if (ok) jours[ok.jour] = { ...ok, aEnvoyer: (j as JourLocal).aEnvoyer === true };
    }
    return { memoire: { version: 1, modeBanc: lu.modeBanc === true, jours }, existait: true };
  } catch {
    // Stockage illisible ou bloqué : on repart d'une mémoire vide, la base de données complète.
    return { memoire: vide, existait: false };
  }
}

function ecrireMemoire(m: Memoire) {
  try {
    window.localStorage.setItem(CLE, JSON.stringify(m));
  } catch {
    // Stockage plein ou bloqué : l'envoi à la base de données garde quand même la séance.
  }
}

const rien = () => () => {};

/** Rendu identique côté serveur et à l'hydratation, puis la séance lue sur le téléphone. */
export default function Entrainement() {
  const surLeTelephone = useSyncExternalStore(rien, () => true, () => false);
  if (!surLeTelephone) return <p className="text-sm text-beto-gray-light">Chargement de ta séance…</p>;
  return <Seance />;
}

/** Garde un nombre et son unité sur la même ligne (« 90 s », « 22,5 lb »). */
function insecable(s: string) {
  return s.replace(/ /g, "\u00a0");
}

function majuscule(s: string) {
  return s.charAt(0).toUpperCase() + s.slice(1);
}

function vignette(image: ImageExercice) {
  return image.vignette === "depart" || !image.arrivee ? image.depart : image.arrivee;
}

/* ---------- La séance ---------- */

function Seance() {
  const [maintenant, setMaintenant] = useState(() => new Date());
  const [{ memoire: memoireInitiale, existait }] = useState(lireMemoire);
  const [memoire, setMemoire] = useState<Memoire>(memoireInitiale);
  const [etat, setEtat] = useState<Etat>("chargement");
  const [ouvert, setOuvert] = useState<Exercice | null>(null);
  const [brouillons, setBrouillons] = useState<Record<string, string>>({});
  const [toutLHistorique, setToutLHistorique] = useState(false);

  const memoireRef = useRef(memoire);
  const disponible = useRef<boolean | null>(null);
  const envoiEnCours = useRef(false);

  const { jour, jourSemaine } = jourEntrainement(maintenant);
  const seance = seanceDuJour(jourSemaine);
  const rec = memoire.jours[jour];
  const modeBanc = rec?.mode_banc ?? memoire.modeBanc;
  const exercices = useMemo(() => (seance ? exercicesDeLaSeance(seance, modeBanc) : []), [seance, modeBanc]);
  const prog = progression(rec, exercices);
  const tousLesJours = useMemo(() => Object.values(memoire.jours), [memoire]);
  const passes = useMemo(() => historique(tousLesJours, jour), [tousLesJours, jour]);

  // Le jour change à 4 h : l'horloge est revérifiée chaque minute et au retour sur l'onglet.
  useEffect(() => {
    const avancer = () => setMaintenant(new Date());
    const id = window.setInterval(avancer, 60_000);
    const auRetour = () => {
      if (document.visibilityState === "visible") avancer();
    };
    document.addEventListener("visibilitychange", auRetour);
    return () => {
      window.clearInterval(id);
      document.removeEventListener("visibilitychange", auRetour);
    };
  }, []);

  // Le téléphone garde toujours la dernière version.
  useEffect(() => {
    memoireRef.current = memoire;
    ecrireMemoire(memoire);
  }, [memoire]);

  const envoyer = useCallback(async () => {
    const m = memoireRef.current;
    if (envoiEnCours.current || disponible.current !== true) return;
    const aEnvoyer = Object.values(m.jours)
      .filter((j) => j.aEnvoyer)
      .sort((a, b) => (a.jour < b.jour ? 1 : -1))
      .slice(0, 60)
      .map(sansDrapeau);
    if (aEnvoyer.length === 0) return;
    envoiEnCours.current = true;
    setEtat("envoi");
    try {
      const res = await fetch(API, { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ jours: aEnvoyer }) });
      if (res.status === 401) {
        window.location.href = "/admin/login";
        return;
      }
      const data = (await res.json().catch(() => ({}))) as { disponible?: boolean };
      if (data.disponible === false) {
        disponible.current = false;
        setEtat("localSeulement");
      } else if (!res.ok) {
        setEtat("erreur");
      } else {
        setMemoire((cur) => ({ ...cur, jours: marquerEnvoyes(cur.jours, aEnvoyer) }));
        setEtat("enregistre");
      }
    } catch {
      setEtat("horsLigne");
    } finally {
      envoiEnCours.current = false;
    }
  }, []);

  const charger = useCallback(async () => {
    try {
      const res = await fetch(API, { cache: "no-store" });
      if (res.status === 401) {
        window.location.href = "/admin/login";
        return;
      }
      const data = (await res.json().catch(() => ({}))) as { disponible?: boolean; jours?: JourEnregistre[] };
      if (!res.ok) {
        setEtat("erreur");
        return;
      }
      if (data.disponible === false) {
        disponible.current = false;
        setEtat("localSeulement");
        return;
      }
      disponible.current = true;
      const serveur = (data.jours ?? []).map(validerJour).filter((j): j is JourEnregistre => j !== null);
      setMemoire((cur) => ({
        ...cur,
        // Sur un nouveau téléphone, le mode banc reprend celui de la dernière séance enregistrée.
        modeBanc: existait || serveur.length === 0 ? cur.modeBanc : serveur[0].mode_banc,
        jours: fusionnerJours(cur.jours, serveur),
      }));
      setEtat("enregistre");
    } catch {
      setEtat("horsLigne");
    }
  }, [existait]);

  // Première lecture de la base de données, puis nouvel essai au retour du réseau et chaque minute.
  useEffect(() => {
    const premier = window.setTimeout(() => void charger(), 0);
    const relancer = () => void (disponible.current === null ? charger() : envoyer());
    window.addEventListener("online", relancer);
    const id = window.setInterval(relancer, 60_000);
    return () => {
      window.clearTimeout(premier);
      window.removeEventListener("online", relancer);
      window.clearInterval(id);
    };
  }, [charger, envoyer]);

  // Envoi peu après chaque modification (le temps de finir de taper un poids).
  useEffect(() => {
    if (!Object.values(memoire.jours).some((j) => j.aEnvoyer)) return;
    const id = window.setTimeout(() => void envoyer(), 700);
    return () => window.clearTimeout(id);
  }, [memoire, envoyer]);

  // Images de la séance gardées en cache : la fenêtre de conseils s'ouvre même sans réseau.
  useEffect(() => {
    if (!seance) return;
    for (const e of exercicesDeLaSeance(seance, modeBanc)) {
      for (const src of [e.image.depart, e.image.arrivee]) {
        if (src) new window.Image().src = src;
      }
    }
  }, [seance, modeBanc]);

  function modifierJour(changer: (r: JourEnregistre, quand: Date) => JourEnregistre) {
    if (!seance) return;
    const quand = new Date();
    setMemoire((m) => {
      const base = m.jours[jour] ?? nouveauJour(jour, seance, m.modeBanc, quand);
      return { ...m, jours: { ...m.jours, [jour]: { ...changer(base, quand), aEnvoyer: true } } };
    });
  }

  function cocher(id: string) {
    modifierJour((r, quand) => basculerExercice(r, id, exercicesDeLaSeance(r.seance, r.mode_banc), quand));
  }

  function saisirPoids(id: string, texte: string) {
    setBrouillons((b) => ({ ...b, [id]: texte }));
    const poids = lirePoids(texte, MAX_HALTERE);
    if (poids === undefined) return;
    if (poids === null && rec?.poids[id] === undefined) return;
    modifierJour((r, quand) => noterPoids(r, id, poids, quand));
  }

  function finirPoids(id: string) {
    setBrouillons((b) => {
      if (b[id] === undefined || lirePoids(b[id], MAX_HALTERE) === undefined) return b;
      const reste = { ...b };
      delete reste[id];
      return reste;
    });
  }

  function basculerModeBanc() {
    const quand = new Date();
    setMemoire((m) => {
      const actif = !(m.jours[jour]?.mode_banc ?? m.modeBanc);
      const jours = { ...m.jours };
      const r = jours[jour];
      if (r) jours[jour] = { ...changerModeBanc(r, actif, quand), aEnvoyer: true };
      return { ...m, modeBanc: actif, jours };
    });
  }

  const apres = prochaineSeance(jourSemaine);
  const texteApres = `${apres.dans === 1 ? "Demain" : `Dans ${apres.dans} jours`} : ${PROGRAMME[apres.seance].titre} (${PROGRAMME[apres.seance].muscles})`;
  const demainRepos = seance !== null && seanceDuJour((jourSemaine + 1) % 7) === null;
  const pourcentage = prog.total ? Math.round((prog.faits / prog.total) * 100) : 0;
  const visibles = toutLHistorique ? passes : passes.slice(0, 10);

  return (
    <div className="max-w-2xl space-y-6">
      <div className="flex flex-wrap items-end justify-between gap-x-4 gap-y-1">
        <div>
          <p className="text-label text-beto-gold-dark">{majuscule(formatJour(jour))}</p>
          <h2 className="font-display text-3xl sm:text-4xl leading-tight mt-1">
            {seance ? PROGRAMME[seance].titre : "Repos — récupération"}
          </h2>
          {seance && (
            <p className="text-sm text-beto-gray mt-0.5">
              {majuscule(PROGRAMME[seance].muscles)}
              {modeBanc ? " · avec banc" : ""}
            </p>
          )}
        </div>
        <p aria-live="polite" className="text-xs text-beto-gray-light max-w-[16rem] sm:text-right">
          {TEXTE_ETAT[etat]}
        </p>
      </div>

      {seance ? (
        <>
          <div className="sticky top-0 z-10 -mx-5 px-5 py-3 bg-beto-offwhite/95 backdrop-blur-sm border-b border-beto-gray-subtle">
            <div className="flex items-baseline justify-between text-sm">
              <span className="font-medium text-beto-black tabular-nums">
                {prog.faits}/{prog.total} exercices faits
              </span>
              <span className="text-beto-gray-light tabular-nums">{pourcentage} %</span>
            </div>
            <div
              role="progressbar"
              aria-label="Exercices faits"
              aria-valuemin={0}
              aria-valuemax={prog.total}
              aria-valuenow={prog.faits}
              className="mt-2 h-2 bg-beto-gray-subtle overflow-hidden"
            >
              <div className="h-full bg-beto-gold transition-[width] duration-500 ease-out" style={{ width: `${pourcentage}%` }} />
            </div>
          </div>

          <div aria-live="polite">
            {prog.termine && (
              <div className="bg-beto-white border border-beto-gold p-5">
                <p className="text-label text-beto-gold-dark">Séance terminée ✓</p>
                <p className="font-display text-2xl mt-1">Bien joué.</p>
                <p className="text-sm text-beto-gray mt-1">
                  Tes poids sont gardés : ils serviront de repère la prochaine fois. {demainRepos ? "Demain : repos — récupération." : `${texteApres}.`}
                </p>
              </div>
            )}
          </div>

          <div className="bg-beto-white border border-beto-gray-subtle divide-y divide-beto-gray-subtle">
            <div className="p-4">
              <p className="text-label text-beto-gold-dark">Échauffement</p>
              <p className="text-sm text-beto-black mt-1">
                {ECHAUFFEMENT} : {exercices[0]?.nom}.
              </p>
            </div>
            <div className="p-4">
              <p className="text-label text-beto-gold-dark">Progression</p>
              <p className="text-sm text-beto-black mt-1">{REGLE_PROGRESSION}</p>
            </div>
          </div>

          <ol className="space-y-3" aria-label={`Séance ${PROGRAMME[seance].titre}`}>
            {exercices.map((e) => (
              <LigneExercice
                key={e.id}
                exercice={e}
                fait={rec?.faits.includes(e.id) ?? false}
                poidsTexte={brouillons[e.id] ?? (rec?.poids[e.id] !== undefined ? formatPoids(rec.poids[e.id]) : "")}
                dernier={e.avecCharge ? dernierPoids(tousLesJours, e.id, jour) : null}
                onCocher={() => cocher(e.id)}
                onPoids={(t) => saisirPoids(e.id, t)}
                onFinPoids={() => finirPoids(e.id)}
                onOuvrir={() => setOuvert(e)}
              />
            ))}
          </ol>
        </>
      ) : (
        <div className="bg-beto-white border border-beto-gray-subtle p-5 sm:p-6">
          <p className="text-sm text-beto-black">
            Aujourd&apos;hui, le muscle se reconstruit : bien dormir, assez de protéines, une marche légère si tu as envie de bouger.
          </p>
          <p className="text-sm text-beto-gray mt-3">{texteApres}.</p>
        </div>
      )}

      <section aria-labelledby="historique">
        <h2 id="historique" className="text-label text-beto-gray mb-3">
          Historique
        </h2>
        {passes.length === 0 ? (
          <p className="text-sm text-beto-gray-light bg-beto-white border border-beto-gray-subtle p-4">
            Tes séances apparaîtront ici, avec les poids notés.
          </p>
        ) : (
          <>
            <ul className="bg-beto-white border border-beto-gray-subtle divide-y divide-beto-gray-subtle">
              {visibles.map((j) => (
                <LigneHistorique key={j.jour} jour={j} />
              ))}
            </ul>
            {passes.length > visibles.length && (
              <button
                type="button"
                onClick={() => setToutLHistorique(true)}
                className="mt-3 px-3 py-2.5 border border-beto-gray-subtle text-xs text-beto-gray hover:border-beto-gold hover:text-beto-black transition-colors"
              >
                Voir toutes les séances ({passes.length})
              </button>
            )}
          </>
        )}
      </section>

      <section aria-labelledby="reglages">
        <h2 id="reglages" className="text-label text-beto-gray mb-3">
          Réglages
        </h2>
        <div className="bg-beto-white border border-beto-gray-subtle p-4 sm:p-5 flex items-start justify-between gap-4">
          <div>
            <p id="banc-titre" className="font-medium text-beto-black">
              J&apos;ai un banc
            </p>
            <p id="banc-detail" className="text-xs text-beto-gray mt-1">
              Développé couché au lieu du floor press, plus le développé incliné ; écarté incliné ; rowing un bras sur le banc ; curl incliné ;
              hip thrust ajouté aux jambes.
            </p>
          </div>
          <button
            type="button"
            role="switch"
            aria-checked={modeBanc}
            aria-labelledby="banc-titre"
            aria-describedby="banc-detail"
            onClick={basculerModeBanc}
            className="shrink-0 p-1.5 -m-1.5 focus-visible:outline-2 focus-visible:outline-beto-gold"
          >
            <span className={`relative block w-14 h-8 rounded-full transition-colors ${modeBanc ? "bg-beto-black" : "bg-beto-gray-subtle"}`}>
              <span
                className={`absolute top-1 left-1 w-6 h-6 rounded-full bg-beto-white shadow-sm transition-transform ${modeBanc ? "translate-x-6" : ""}`}
              />
            </span>
          </button>
        </div>
      </section>

      <FicheExercice exercice={ouvert} onFermer={() => setOuvert(null)} />
    </div>
  );
}

/* ---------- Un exercice de la liste ---------- */

function LigneExercice({
  exercice: e,
  fait,
  poidsTexte,
  dernier,
  onCocher,
  onPoids,
  onFinPoids,
  onOuvrir,
}: {
  exercice: Exercice;
  fait: boolean;
  poidsTexte: string;
  dernier: { poids: number; jour: string } | null;
  onCocher: () => void;
  onPoids: (texte: string) => void;
  onFinPoids: () => void;
  onOuvrir: () => void;
}) {
  const idCase = `fait-${e.id}`;
  const idPoids = `poids-${e.id}`;
  const [enSaisie, setEnSaisie] = useState(false);
  const lu = lirePoids(poidsTexte, MAX_HALTERE);
  const invalide = poidsTexte !== "" && lu === undefined;
  const tropLourd = invalide && lirePoids(poidsTexte) !== undefined;
  // Un poids absent du cadran (ex. 27,5) est gardé, mais signalé une fois la saisie finie.
  const horsCadran = !enSaisie && typeof lu === "number" ? cransVoisins(lu, CRANS_HALTERE) : null;
  const suivant = dernier ? cranSuivant(dernier.poids, CRANS_HALTERE) : null;

  return (
    <li className={`border p-3 sm:p-4 flex gap-3 transition-colors ${fait ? "bg-beto-offwhite border-beto-gold/60" : "bg-beto-white border-beto-gray-subtle"}`}>
      <button
        type="button"
        onClick={onOuvrir}
        aria-label={`Agrandir l'image et voir les conseils : ${e.nom}`}
        className="relative shrink-0 w-[60px] h-[60px] rounded-lg overflow-hidden bg-beto-sand focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-beto-gold"
      >
        <Image
          src={vignette(e.image)}
          alt=""
          fill
          sizes="60px"
          unoptimized
          className={`object-cover transition-opacity ${fait ? "opacity-60" : ""}`}
          style={{ objectPosition: e.image.cadrage ?? "50% 50%" }}
        />
      </button>

      <div className="flex-1 min-w-0">
        <label
          htmlFor={idCase}
          className={`block font-medium leading-snug cursor-pointer ${fait ? "text-beto-gray line-through decoration-beto-gold" : "text-beto-black"}`}
        >
          {e.nom}
        </label>
        <p className="text-sm text-beto-gray mt-0.5 tabular-nums">
          {e.series} × {e.reps}
          {e.unite ? ` ${e.unite}` : ""} · repos {insecable(e.repos)}
        </p>
        {e.precision && <p className="text-xs text-beto-gray-light mt-0.5">{e.precision}</p>}

        {e.avecCharge && (
          <div className="mt-2 flex flex-wrap items-center gap-x-3 gap-y-1">
            <span className="flex items-center gap-1.5">
              <label htmlFor={idPoids} className="sr-only">
                Poids d&apos;un haltère pour {e.nom}, en livres
              </label>
              <input
                id={idPoids}
                type="text"
                inputMode="decimal"
                autoComplete="off"
                enterKeyHint="done"
                placeholder="—"
                value={poidsTexte}
                onChange={(ev) => onPoids(ev.target.value)}
                onFocus={() => setEnSaisie(true)}
                onBlur={() => {
                  setEnSaisie(false);
                  onFinPoids();
                }}
                aria-invalid={invalide || undefined}
                aria-describedby={`${idPoids}-aide`}
                className={`w-20 px-2.5 py-2 border bg-beto-white text-base tabular-nums text-beto-black placeholder:text-beto-gray-light focus:outline-none focus:border-beto-gold ${
                  invalide ? "border-red-700" : "border-beto-gray-subtle"
                }`}
              />
              <span className="text-sm text-beto-gray" aria-hidden>
                lb
              </span>
            </span>
            <p id={`${idPoids}-aide`} className="text-xs text-beto-gray-light">
              {invalide ? (
                <span className="text-red-700">
                  {tropLourd
                    ? `Maximum ${formatPoids(MAX_HALTERE)}\u00a0lb : le plus lourd cran de tes haltères`
                    : "Un nombre en lb, ex. 22,5"}
                </span>
              ) : horsCadran ? (
                <span className="text-beto-gold-dark">
                  Pas un cran de tes haltères :{" "}
                  {[horsCadran.dessous, horsCadran.dessus]
                    .filter((c): c is number => c !== null)
                    .map((c) => `${formatPoids(c)}\u00a0lb`)
                    .join(" ou ")}
                  &nbsp;?
                </span>
              ) : dernier ? (
                <>
                  Dernière fois : <span className="font-medium text-beto-black">{formatPoids(dernier.poids)}{"\u00a0"}lb</span> · {formatJour(dernier.jour, true)}
                  <span className="block">
                    {suivant !== null
                      ? `Cran suivant : ${formatPoids(suivant)}\u00a0lb`
                      : "Déjà le max de tes haltères : ajoute des reps"}
                  </span>
                </>
              ) : (
                "Première fois : note le poids d’un haltère"
              )}
            </p>
          </div>
        )}
      </div>

      <span className="relative shrink-0 self-start w-12 h-12">
        <input
          id={idCase}
          type="checkbox"
          checked={fait}
          onChange={onCocher}
          className="peer block appearance-none w-12 h-12 border-2 border-beto-gray-subtle bg-beto-white cursor-pointer transition-colors checked:bg-beto-black checked:border-beto-black focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-beto-gold"
        />
        <Check
          aria-hidden
          strokeWidth={3}
          className="pointer-events-none absolute inset-0 m-auto w-7 h-7 text-beto-white opacity-0 transition-opacity peer-checked:opacity-100"
        />
      </span>
    </li>
  );
}

/* ---------- Une soirée passée ---------- */

function LigneHistorique({ jour: j }: { jour: JourEnregistre }) {
  const exercices = exercicesDeLaSeance(j.seance, j.mode_banc);
  const p = progression(j, exercices);
  const ordre = [...exercices.map((e) => e.id), ...Object.keys(j.poids)];
  const poids = [...new Set(ordre)].filter((id) => j.poids[id] !== undefined);

  return (
    <li className="px-4 py-3">
      <div className="flex items-baseline justify-between gap-3 text-sm">
        <span className="text-beto-black">
          {majuscule(formatJour(j.jour))} · {PROGRAMME[j.seance].titre}
        </span>
        <span className={`shrink-0 tabular-nums ${p.termine ? "text-emerald-700" : "text-beto-gray-light"}`}>
          {p.termine ? "Terminée ✓" : `${p.faits}/${p.total}`}
        </span>
      </div>
      {poids.length > 0 && (
        <p className="text-xs text-beto-gray mt-1">{poids.map((id) => `${nomExercice(id)} ${formatPoids(j.poids[id])}\u00a0lb`).join(" · ")}</p>
      )}
    </li>
  );
}

/* ---------- Fenêtre : image agrandie et conseils ---------- */

function FicheExercice({ exercice, onFermer }: { exercice: Exercice | null; onFermer: () => void }) {
  const ref = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    const d = ref.current;
    if (!d) return;
    if (exercice && !d.open) d.showModal();
    if (!exercice && d.open) d.close();
  }, [exercice]);

  const image = exercice?.image;
  return (
    <dialog
      ref={ref}
      onClose={onFermer}
      onClick={(ev) => {
        if (ev.target === ref.current) ref.current.close();
      }}
      aria-labelledby="fiche-titre"
      className="m-auto w-[min(42rem,calc(100%-1.5rem))] max-h-[92dvh] overflow-y-auto p-0 bg-beto-white text-beto-black border border-beto-gray-subtle backdrop:bg-beto-ink/70"
    >
      {exercice && image && (
        <div className="p-4 sm:p-6">
          <div className="flex items-start justify-between gap-3">
            <div className="min-w-0">
              <p className="text-label text-beto-gold-dark tabular-nums">
                {exercice.series} × {exercice.reps}
                {exercice.unite ? ` ${exercice.unite}` : ""} · repos {insecable(exercice.repos)}
              </p>
              <h2 id="fiche-titre" className="font-display text-3xl leading-tight mt-1">
                {exercice.nom}
              </h2>
            </div>
            <button
              type="button"
              onClick={() => ref.current?.close()}
              aria-label="Fermer"
              className="shrink-0 w-11 h-11 -mr-2 -mt-1 flex items-center justify-center text-beto-gray hover:text-beto-black focus-visible:outline-2 focus-visible:outline-beto-gold"
            >
              <X aria-hidden className="w-6 h-6" />
            </button>
          </div>

          <div className={`mt-4 grid gap-2 ${image.arrivee ? "sm:grid-cols-2" : ""}`}>
            <Figure src={image.depart} alt={`${exercice.nom}${image.arrivee ? ", position de départ" : ""}`} legende={image.arrivee ? "Départ" : undefined} />
            {image.arrivee && <Figure src={image.arrivee} alt={`${exercice.nom}, position d'arrivée`} legende="Arrivée" />}
          </div>
          {image.note && <p className="text-xs text-beto-gray mt-2">{image.note}</p>}

          <h3 className="text-label text-beto-gray mt-5">Conseils de forme</h3>
          <ul className="mt-2 space-y-2 text-sm text-beto-black">
            {exercice.conseils.map((c) => (
              <li key={c} className="flex gap-2.5">
                <span aria-hidden className="text-beto-gold-dark">
                  —
                </span>
                <span>{c}</span>
              </li>
            ))}
          </ul>
          {exercice.precision && <p className="text-sm text-beto-gray mt-3">{exercice.precision}</p>}

          <p className="text-[11px] text-beto-gray-light mt-5">
            {image.type === "photo" ? "Photos : free-exercise-db (domaine public)." : "Illustration simplifiée, dessinée pour cette section."}
          </p>
        </div>
      )}
    </dialog>
  );
}

function Figure({ src, alt, legende }: { src: string; alt: string; legende?: string }) {
  return (
    <figure>
      <div className="relative aspect-[3/2] bg-beto-sand">
        <Image src={src} alt={alt} fill unoptimized sizes="(min-width: 640px) 20rem, 100vw" className="object-contain" />
      </div>
      {legende && <figcaption className="text-xs text-beto-gray-light mt-1">{legende}</figcaption>}
    </figure>
  );
}
