/**
 * Programme de l'« Entraînement du soir » (section Perso de Rayane, /admin/perso).
 *
 * Tout ce qui se change à la main est ici : exercices, séries, répétitions,
 * repos, conseils, photos et ce que change le mode « J'ai un banc ».
 * L'identifiant (`id`) d'un exercice sert à l'historique des poids : ne pas le
 * changer, sinon « Dernière fois » repart de zéro pour cet exercice.
 *
 * Photos : base libre de droits free-exercise-db (github.com/yuhonas/free-exercise-db,
 * domaine public, licence Unlicense), copiées dans public/perso/entrainement.
 * Illustrations SVG : dessinées pour ce projet, quand aucune photo ne montre
 * le bon mouvement (écarté et pull-over au sol : la base les montre sur un banc).
 */

export type SeanceId = "push" | "pull" | "legs";

export type ImageExercice = {
  type: "photo" | "illustration";
  /** Position de départ (ou l'illustration). */
  depart: string;
  /** Position d'arrivée, si la photo existe. */
  arrivee?: string;
  /** Image montrée en miniature. Par défaut : l'arrivée si elle existe. */
  vignette?: "depart" | "arrivee";
  /** Cadrage de la miniature carrée (CSS object-position). */
  cadrage?: string;
  /** Écart entre la photo et l'exercice fait, dit clairement. */
  note?: string;
};

export type Exercice = {
  id: string;
  nom: string;
  series: number;
  /** Affichage tel quel : « 8–12 », « max », « 45 s ». */
  reps: string;
  /** « par côté », « par jambe ». */
  unite?: string;
  repos: string;
  /** Consigne de la séance (tempo, arrêt avant l'échec…). */
  precision?: string;
  /** Avec haltères : champ « lb », « Dernière fois » et règle de progression. */
  avecCharge: boolean;
  image: ImageExercice;
  conseils: string[];
};

export type Seance = { id: SeanceId; titre: string; muscles: string; exercices: Exercice[] };

const DOSSIER = "/perso/entrainement";

/** Photo de free-exercise-db : `${slug}-0.jpg` (départ) et `${slug}-1.jpg` (arrivée). */
function photo(slug: string, options: Omit<ImageExercice, "type" | "depart" | "arrivee"> & { sansDepart?: boolean } = {}): ImageExercice {
  const { sansDepart, ...reste } = options;
  return sansDepart
    ? { type: "photo", depart: `${DOSSIER}/${slug}-1.jpg`, ...reste }
    : { type: "photo", depart: `${DOSSIER}/${slug}-0.jpg`, arrivee: `${DOSSIER}/${slug}-1.jpg`, ...reste };
}

function illustration(fichier: string): ImageExercice {
  return { type: "illustration", depart: `${DOSSIER}/${fichier}` };
}

/* ---------- Lundi = Push · Mardi = Pull · Mercredi = Legs · Jeudi = Push · Vendredi = Pull · Samedi = Legs · Dimanche = Repos ---------- */

/** Index = jour de la semaine (0 = dimanche). `null` = repos. */
export const SEMAINE: readonly (SeanceId | null)[] = [null, "push", "pull", "legs", "push", "pull", "legs"];

export const PROGRAMME: Record<SeanceId, Seance> = {
  push: {
    id: "push",
    titre: "Push",
    muscles: "pectoraux, épaules, triceps",
    exercices: [
      {
        id: "floor-press",
        nom: "Floor press haltères",
        series: 4,
        reps: "8–12",
        repos: "2 min",
        avecCharge: true,
        image: photo("dumbbell-floor-press", { vignette: "depart" }),
        conseils: [
          "Coudes à environ 45° du corps, pas à 90°.",
          "Descends jusqu'à ce que les triceps touchent le sol, pause d'une seconde, puis pousse.",
          "Pieds au sol, bas du dos neutre.",
        ],
      },
      {
        id: "developpe-militaire",
        nom: "Développé militaire debout",
        series: 4,
        reps: "8–10",
        repos: "2 min",
        avecCharge: true,
        image: photo("standing-dumbbell-press"),
        conseils: [
          "Serre les fessiers et les abdos : le dos ne se cambre pas.",
          "Pousse au-dessus de la tête, biceps près des oreilles.",
          "Redescends jusqu'au niveau du menton, sous contrôle.",
        ],
      },
      {
        id: "pompes-halteres",
        nom: "Pompes mains sur haltères",
        series: 3,
        reps: "max",
        repos: "90 s",
        precision: "Arrête 1 à 2 reps avant l'échec.",
        avecCharge: false,
        image: photo("close-grip-push-up-off-of-a-dumbbell", { vignette: "depart" }),
        conseils: [
          "Haltères à la largeur des épaules, poignets bien droits.",
          "Corps gainé de la tête aux talons, coudes à 45°.",
          "Descends sous le niveau des haltères pour étirer les pectoraux.",
        ],
      },
      {
        id: "elevations-laterales",
        nom: "Élévations latérales",
        series: 4,
        reps: "12–15",
        repos: "60 s",
        avecCharge: true,
        image: photo("side-lateral-raise"),
        conseils: [
          "Coudes légèrement fléchis, monte jusqu'à la hauteur des épaules, pas plus.",
          "Mène avec les coudes, pas avec les mains.",
          "Pas d'élan : 2 s pour redescendre.",
        ],
      },
      {
        id: "ecarte-sol",
        nom: "Écarté au sol",
        series: 3,
        reps: "12",
        repos: "60 s",
        avecCharge: true,
        image: illustration("ecarte-au-sol.svg"),
        conseils: [
          "Coudes légèrement fléchis et fixes du début à la fin.",
          "Ouvre jusqu'à ce que les coudes touchent doucement le sol.",
          "Ramène les haltères en serrant les pectoraux, sans les cogner.",
        ],
      },
      {
        id: "extension-triceps",
        nom: "Extension triceps au-dessus de la tête",
        series: 3,
        reps: "10–12",
        repos: "60 s",
        avecCharge: true,
        image: photo("standing-dumbbell-triceps-extension"),
        conseils: [
          "Un haltère tenu à deux mains, coudes pointés vers l'avant.",
          "Seuls les avant-bras bougent : les coudes restent près de la tête.",
          "Descends derrière la tête pour bien étirer, puis tends sans claquer les coudes.",
        ],
      },
    ],
  },

  pull: {
    id: "pull",
    titre: "Pull",
    muscles: "dos, arrière d'épaule, biceps",
    exercices: [
      {
        id: "rowing-un-bras",
        nom: "Rowing un bras",
        series: 4,
        reps: "8–12",
        unite: "par côté",
        repos: "2 min",
        avecCharge: true,
        image: photo("one-arm-dumbbell-row", { note: "La photo montre la version avec appui sur un banc : le mouvement est le même." }),
        conseils: [
          "Sans banc : une main en appui sur une chaise solide ou sur la cuisse avant, dos plat.",
          "Tire le coude vers la hanche, pas vers le haut.",
          "Étire bien en bas, serre l'omoplate en haut.",
        ],
      },
      {
        id: "rowing-penche",
        nom: "Rowing penché deux bras",
        series: 3,
        reps: "10",
        repos: "2 min",
        avecCharge: true,
        image: photo("bent-over-two-dumbbell-row"),
        conseils: [
          "Penché à environ 45°, dos plat, genoux légèrement fléchis.",
          "Tire les deux coudes vers les hanches et serre les omoplates.",
          "Le buste ne remonte pas pendant le tirage.",
        ],
      },
      {
        id: "pullover-sol",
        nom: "Pull-over au sol",
        series: 3,
        reps: "12",
        repos: "90 s",
        avecCharge: true,
        image: illustration("pullover-au-sol.svg"),
        conseils: [
          "Un haltère tenu à deux mains par une extrémité, bras presque tendus.",
          "Descends derrière la tête jusqu'à frôler le sol, sans cambrer le dos.",
          "Remonte au-dessus de la poitrine en gardant les coudes fixes.",
        ],
      },
      {
        id: "oiseau",
        nom: "Oiseau (arrière d'épaule)",
        series: 3,
        reps: "15",
        repos: "60 s",
        avecCharge: true,
        image: photo("seated-bent-over-rear-delt-raise", {
          note: "La photo montre la version assise au bout d'un banc : debout penché ou sur une chaise, c'est le même mouvement.",
        }),
        conseils: [
          "Penché presque à l'horizontale, dos plat.",
          "Ouvre les bras sur les côtés, coudes légèrement fléchis, petits poids.",
          "Mène avec les coudes, sans élan.",
        ],
      },
      {
        id: "shrugs",
        nom: "Shrugs",
        series: 3,
        reps: "12–15",
        repos: "60 s",
        avecCharge: true,
        image: photo("dumbbell-shrug"),
        conseils: [
          "Bras tendus, haltères le long du corps.",
          "Monte les épaules vers les oreilles, tiens 1 seconde en haut.",
          "Pas de rotation des épaules : seulement haut et bas.",
        ],
      },
      {
        id: "curl-marteau",
        nom: "Curl marteau",
        series: 3,
        reps: "10–12",
        repos: "60 s",
        avecCharge: true,
        image: photo("hammer-curls"),
        conseils: [
          "Paumes face à face du début à la fin.",
          "Coudes collés au corps, pas de balancement.",
          "Descends lentement, bras presque tendus en bas.",
        ],
      },
      {
        id: "curl",
        nom: "Curl classique",
        series: 2,
        reps: "12",
        repos: "60 s",
        avecCharge: true,
        image: photo("dumbbell-bicep-curl"),
        conseils: [
          "Paumes vers l'avant, coudes collés au corps.",
          "Monte sans balancer le buste, serre le biceps en haut.",
          "2 à 3 s pour redescendre.",
        ],
      },
    ],
  },

  legs: {
    id: "legs",
    titre: "Legs",
    muscles: "jambes, fessiers, abdos",
    exercices: [
      {
        id: "squat-goblet",
        nom: "Squat goblet",
        series: 4,
        reps: "10–15",
        repos: "2 min",
        precision: "Descente en 3 s.",
        avecCharge: true,
        image: photo("goblet-squat", { note: "La photo montre un kettlebell : un haltère se tient de la même façon, à la verticale contre la poitrine." }),
        conseils: [
          "Haltère tenu à la verticale contre la poitrine, coudes vers le bas.",
          "Descends en 3 secondes, cuisses au moins parallèles au sol.",
          "Genoux dans l'axe des orteils, talons collés au sol.",
        ],
      },
      {
        id: "souleve-roumain",
        nom: "Soulevé de terre roumain",
        series: 4,
        reps: "8–12",
        repos: "2 min",
        avecCharge: true,
        image: photo("stiff-legged-dumbbell-deadlift"),
        conseils: [
          "Genoux légèrement fléchis et fixes : c'est la hanche qui recule.",
          "Haltères qui glissent le long des cuisses, dos plat.",
          "Descends jusqu'à l'étirement des ischios (mi-tibia environ), puis pousse les hanches vers l'avant.",
        ],
      },
      {
        id: "fentes-bulgares",
        nom: "Fentes bulgares",
        series: 3,
        reps: "8–10",
        unite: "par jambe",
        repos: "90 s",
        avecCharge: true,
        image: photo("split-squat-with-dumbbells", { cadrage: "50% 40%" }),
        conseils: [
          "Pied arrière posé sur une chaise, un sofa ou le banc ; pied avant assez loin devant.",
          "Descends droit vers le bas, le genou arrière vers le sol.",
          "Pousse dans le talon avant pour remonter.",
        ],
      },
      {
        id: "fentes-marchees",
        nom: "Fentes marchées",
        series: 3,
        reps: "12",
        unite: "par jambe",
        repos: "90 s",
        avecCharge: true,
        image: photo("dumbbell-lunges"),
        conseils: [
          "Grand pas vers l'avant, genou arrière qui frôle le sol.",
          "Buste droit, haltères le long du corps.",
          "Pousse dans le talon avant pour enchaîner le pas suivant.",
        ],
      },
      {
        id: "mollets",
        nom: "Mollets sur une jambe",
        series: 4,
        reps: "15",
        unite: "par jambe",
        repos: "60 s",
        avecCharge: true,
        image: photo("standing-dumbbell-calf-raise", { note: "La photo montre la version à deux jambes : fais-la sur une jambe, l'autre pied derrière la cheville." }),
        conseils: [
          "Avant du pied sur une marche, talon dans le vide.",
          "Descends le talon bas, pause 1 s, puis monte le plus haut possible.",
          "Haltère dans la main du même côté, l'autre main en appui au mur.",
        ],
      },
      {
        id: "crunch-haltere",
        nom: "Crunch avec haltère",
        series: 3,
        reps: "15",
        repos: "60 s",
        avecCharge: true,
        image: photo("crunches", { note: "La photo montre le crunch sans charge : tiens l'haltère contre la poitrine." }),
        conseils: [
          "Haltère tenu contre la poitrine, genoux pliés.",
          "Enroule le haut du dos : les omoplates décollent, le bas du dos reste au sol.",
          "Expire en montant, sans tirer sur la nuque.",
        ],
      },
      {
        id: "planche",
        nom: "Planche",
        series: 3,
        reps: "45 s",
        repos: "60 s",
        avecCharge: false,
        image: photo("plank", { sansDepart: true }),
        conseils: [
          "Avant-bras au sol, coudes sous les épaules.",
          "Corps droit de la tête aux talons : serre les fessiers et les abdos.",
          "Respire normalement ; arrête la série si les hanches tombent.",
        ],
      },
    ],
  },
};

/* ---------- Mode « J'ai un banc » ---------- */

const developpeCouche: Exercice = {
  id: "developpe-couche",
  nom: "Développé couché haltères",
  series: 4,
  reps: "8–12",
  repos: "2 min",
  avecCharge: true,
  image: photo("dumbbell-bench-press"),
  conseils: [
    "Omoplates serrées et collées au banc, pieds au sol.",
    "Descends les haltères au niveau de la poitrine, coudes à 45°.",
    "Pousse en rapprochant légèrement les haltères en haut.",
  ],
};

const developpeIncline: Exercice = {
  id: "developpe-incline",
  nom: "Développé incliné haltères",
  series: 3,
  reps: "8–12",
  repos: "90 s",
  avecCharge: true,
  image: photo("incline-dumbbell-press"),
  conseils: [
    "Banc à environ 30°, pas plus : au-delà, ce sont surtout les épaules qui travaillent.",
    "Descends vers le haut de la poitrine, coudes à 45°.",
    "Omoplates serrées, pas de rebond en bas.",
  ],
};

const ecarteIncline: Exercice = {
  id: "ecarte-incline",
  nom: "Écarté incliné",
  series: 3,
  reps: "12",
  repos: "60 s",
  avecCharge: true,
  image: photo("incline-dumbbell-flyes"),
  conseils: [
    "Banc à environ 30°, coudes légèrement fléchis et fixes.",
    "Ouvre jusqu'à sentir l'étirement des pectoraux, pas plus loin.",
    "Remonte en arc de cercle, comme pour serrer un arbre.",
  ],
};

const rowingUnBrasBanc: Exercice = {
  id: "rowing-un-bras-banc",
  nom: "Rowing un bras, appui sur le banc",
  series: 4,
  reps: "8–12",
  unite: "par côté",
  repos: "2 min",
  avecCharge: true,
  image: photo("one-arm-dumbbell-row"),
  conseils: [
    "Genou et main du même côté sur le banc, dos plat parallèle au sol.",
    "Tire le coude vers la hanche, pas vers le haut.",
    "Étire bien en bas, serre l'omoplate en haut.",
  ],
};

const curlIncline: Exercice = {
  id: "curl-incline",
  nom: "Curl incliné",
  series: 2,
  reps: "12",
  repos: "60 s",
  avecCharge: true,
  image: photo("incline-dumbbell-curl"),
  conseils: [
    "Banc à 45–60°, bras qui pendent derrière le corps.",
    "Coudes immobiles, paumes vers l'avant.",
    "Descente lente : l'étirement en bas fait le travail.",
  ],
};

const hipThrust: Exercice = {
  id: "hip-thrust",
  nom: "Hip thrust haltère",
  series: 4,
  reps: "10–12",
  repos: "90 s",
  avecCharge: true,
  image: photo("barbell-hip-thrust", { note: "La photo montre une barre : pose l'haltère en travers des hanches, le mouvement est le même." }),
  conseils: [
    "Haut du dos appuyé sur le bord du banc, haltère posé sur les hanches.",
    "Monte jusqu'à une ligne épaules-hanches-genoux, menton rentré.",
    "Serre les fessiers 1 seconde en haut, tibias verticaux.",
  ],
};

export const AVEC_BANC: {
  /** Exercice remplacé (id) → exercice de remplacement. */
  remplacements: Record<string, Exercice>;
  /** Exercices ajoutés à une séance, juste après `apres` (id après remplacement). */
  ajouts: { seance: SeanceId; apres: string; exercice: Exercice }[];
} = {
  remplacements: {
    "floor-press": developpeCouche,
    "ecarte-sol": ecarteIncline,
    "rowing-un-bras": rowingUnBrasBanc,
    curl: curlIncline,
  },
  ajouts: [
    { seance: "push", apres: "developpe-couche", exercice: developpeIncline },
    { seance: "legs", apres: "souleve-roumain", exercice: hipThrust },
  ],
};

/** Tous les exercices possibles, avec ou sans banc (validation et historique). */
export const TOUS_LES_EXERCICES: Exercice[] = [
  ...Object.values(PROGRAMME).flatMap((s) => s.exercices),
  ...Object.values(AVEC_BANC.remplacements),
  ...AVEC_BANC.ajouts.map((a) => a.exercice),
];

/** Suivi du nom du premier exercice de la séance. */
export const ECHAUFFEMENT = "5 min de cardio léger, puis 1 série légère du premier exercice";

/* ---------- Matériel ---------- */

/**
 * Les deux haltères ajustables IMFIT de Rayane (photo du 8 déc. 2026) :
 * 15 crans par haltère, de 5 à 25 lb par 2,5 lb, puis par 5 lb jusqu'à 50, et 52,5.
 * S'il achète d'autres haltères, changer cette liste : le cran suivant,
 * le maximum et la vérification des poids suivent.
 */
export const CRANS_HALTERE: readonly number[] = [5, 7.5, 10, 12.5, 15, 17.5, 20, 22.5, 25, 30, 35, 40, 45, 50, 52.5];

export const REGLE_PROGRESSION =
  "Quand tu atteins le haut de la fourchette de reps sur toutes les séries, passe au cran suivant de tes haltères à la séance d'après : +2,5 lb jusqu'à 25 lb, puis +5 lb. Au maximum (52,5 lb), ajoute 1 ou 2 reps ou ralentis la descente à 3 s. Les poids se notent par haltère.";
