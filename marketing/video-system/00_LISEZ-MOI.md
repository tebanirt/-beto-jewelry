# Système vidéo Beto Jewelry : état au 20 décembre 2026

Travail commencé le 20 décembre 2026, **interrompu avant la fin** (limite d'usage atteinte pendant l'écriture). Rien n'a été publié. Aucune table n'a été créée dans Supabase.

## Ce qui est ici

| Fichier | Contenu | État |
|---|---|---|
| `01_conclusions_recherche.md` | Conclusions de recherche, avec sources | Écrit, non relu |
| `02_cadre_creatif.md` | Psychologie de l'attention, structures de récit, rétention | Écrit, non relu |
| `03_accroches_50.md` | Accroches en français et en anglais, avec la première image | Écrit, peut-être coupé à la fin, non relu |
| `04_cinematographie_eclairage.md` | Réglages de l'iPhone et de Blackmagic Camera, 8 éclairages | Écrit, non relu. Aucune valeur testée sur le plateau |
| `05_davinci_resolve.md` | Montage, étalonnage et export dans DaVinci Resolve | Écrit, non relu |
| `06_audio.md` | Manuel du son | **Pas écrit** |
| `07_concepts_100.md` | 100 idées de contenu | **Pas écrit** |
| `08_strategie_par_plateforme.md` | Instagram, TikTok, YouTube Shorts | Écrit, non relu |
| `09_mesure_performance.md` | Mesures, diagnostic, tests, rapport de la semaine | Écrit, non relu |
| `10_systeme_hebdomadaire.md` | Rythme de la semaine et contrôle de qualité | Écrit, non relu |
| `12_audit_et_feuille_de_route.md` | Ce qui existe déjà, ce qui manque, plan en 3 phases | Écrit, non relu |
| `templates/` | 7 gabarits (brief, script, storyboard, plans, montage, publication, rapport) | Écrits, non relus |
| `proposition_migration_idees_contenu.sql` | Tables pour les idées et les tests | **Proposition, non appliquée** |
| `outils/reel_cut.py` et `outils/specs/` | Outil de montage et les 8 fiches des vidéos du sprint | Testé : 8 vidéos rendues |

« Non relu » veut dire : écrit par un agent, pas vérifié ligne par ligne. À lire comme un brouillon.

## L'outil de montage

```
python3 outils/reel_cut.py outils/specs/BETO_F01_secret_FR.json --clips <dossier des clips> --out <dossier de sortie>
```

Il refuse une fiche si un texte ne reste pas assez longtemps à l'écran (0,7 s + 1 s par 13 caractères, jamais moins de 2 s, 2,5 s pour l'accroche), si un plan dépasse la durée du clip, ou si un zoom agrandit l'image au-delà de sa résolution. Il écrit la vidéo, une planche de contrôle et une fiche de ce qui a été rendu. Il ne publie rien.

## Ce qui reste à faire

1. Écrire `06_audio.md` et `07_concepts_100.md`.
2. Relire les fichiers écrits par les agents.
3. Décider si on crée les tables de la proposition SQL.
4. Voir aussi `../reels-sprint/` : stratégie, 30 concepts, scripts de voix, calendrier, notes de montage.
