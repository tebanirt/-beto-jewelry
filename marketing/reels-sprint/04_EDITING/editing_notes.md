# Notes de montage : sprint du 20 décembre 2026

Ce qui a été monté pendant le sprint, avec les réglages exacts pour le refaire.
Rien n'a été publié. Les fichiers vidéo ne sont pas dans ce dépôt (trop lourds) : ils ont été envoyés à Rayane dans la conversation.

> **Mise à jour du 20 décembre, en soirée.** Ce document décrit la première version des montages.
> Les versions finales ont des textes plus courts et des plans plus longs, pour respecter la règle
> de lecture (au moins 2 s par plan, 2,5 s pour l'accroche). Deux cadrages ont aussi été corrigés
> après une vérification image par image : la bague passait sous le texte dans le plan 2 de A03
> et dans le plan du rubis de F01 et F01b.
> **La référence, ce sont les fiches** de `marketing/video-system/outils/specs/` : elles donnent
> les coupes, les cadrages et les textes exacts des fichiers finaux, et `reel_cut.py` les refait
> à l'identique.

## Vidéos rendues

| Fichier | Durée | Bague | Première image | État |
|---|---|---|---|---|
| `BETO_F01_secret_FR.mp4` | 14 s | Marquise, anneau gravé, pierre rouge cachée | Marquise de face en macro | Reel principal |
| `BETO_F01_secret_EN.mp4` | 14 s | idem | idem | Version anglaise |
| `BETO_F01_secret_CLEAN_sans_texte.mp4` | 14 s | idem | idem | Sans texte, pour ajouter le texte dans l'app |
| `BETO_F01b_accroche_interieur_FR.mp4` | 13,5 s | idem | Pierre rouge dans l'anneau | Variante d'accroche (autre première image, autre texte) |
| `BETO_A01_halo_cache_FR.mp4` / `_EN.mp4` | 11,5 s | Marquise à halo caché | Marquise de face | Montage alternatif 1 |
| `BETO_A02_pierre_rose_FR.mp4` | 9 s | Solitaire à pierre rose | Pierre rose en gros plan | Montage alternatif 2 |
| `BETO_A03_alternance_FR.mp4` | 8,5 s | Marquise, anneau de pierres en alternance | Anneau de pierres | Montage alternatif 3 |

Aucune vidéo n'a de musique : piste audio muette. Voir `sound_design_notes.md`.

## Liste de coupes du reel principal (F01)

Coupes franches sur une grille de 0,5 s (120 battements par minute).

| # | Clip | Entrée | Durée | Cadrage | Texte FR | Texte EN |
|---|---|---|---|---|---|---|
| 1 | C085 | 0,4 s | 3,0 s | plein cadre | Cette bague cache un secret. | This ring hides a secret. |
| 2 | C088 | 7,6 s | 3,5 s | 2x natif, centre 0,50 / 0,47 | Une pierre cachée, à l'intérieur. | A hidden stone, inside the band. |
| 3 | C085 | 4,6 s | 2,5 s | plein cadre | Un anneau gravé. | An engraved band. |
| 4 | C089 | 6,0 s | 2,5 s | 1,5x, centre 0,50 / 0,667 | Dessinée sur mesure. | Custom designed. |
| 5 | C085 | 16,0 s | 2,5 s | plein cadre | BETO JEWELRY, CONSULTATION GRATUITE · MONTRÉAL | FREE CONSULTATION · MONTRÉAL |

La dernière image revient à la première (marquise de face) : la vidéo boucle sans à-coup.

## Techniques qui ont marché

- **Recadrage dans la 4K.** Les clips font 2160 × 3840. Un recadrage 2x donne un gros plan en 1080 × 1920 sans agrandir un seul pixel. Un seul clip large (C088) devient un plan macro net.
- **Bague en haut, texte en bas.** La bague est centrée vers 40 % de la hauteur, le texte vers 74 %. Rien ne couvre la pierre et le texte reste au-dessus de la zone des boutons d'Instagram.
- **Une idée par plan.** Un plan, une phrase courte, coupe franche. Chaque texte reste au moins 0,7 s + 1 s par 13 caractères.
- **Vitesse réelle du plateau.** Aucun ralenti artificiel, aucun fondu.
- **Étalonnage léger.** Contraste +7 %, saturation +14 %, gamma 0,97, une seule netteté à la taille finale. L'or redevient jaune sans teinter le diamant.
- **Typographie de la marque.** Bodoni Moda pour la phrase, Jost en petites capitales espacées pour la ligne du bas.

## Réglages d'export

1080 × 1920, 24 images par seconde (cadence d'origine), H.264, CRF 15, Rec.709, audio AAC muet 48 kHz, démarrage rapide. Environ 20 Mb/s.

## Trois concepts prêts à assembler (coupes déjà choisies)

1. **Attends le reflet** (6 s, boucle). C085 de 15,5 à 18,5 s, plein cadre, puis C085 de 0,4 à 3,4 s. Texte unique : « Attends le reflet. »
2. **Trois angles, une bague** (9 s). C090 recadré 1,4x, centre 0,50 / 0,36 : 0,5 à 3,5 s (profil), 11,5 à 14,5 s (face), 16 à 19 s (dos). Textes : « De profil. » « De face. » « De dos. »
3. **La pierre verte** (8 s). C079 de 15,2 à 18,2 s recadré 2x sur l'intérieur de l'anneau, puis C077 de 3,2 à 5,7 s. Accroche : « Tu as vu la pierre verte ? » À faire seulement quand Rayane a confirmé la nature de la pierre.

## Outil

Le script de rendu est dans `04_EDITING/scripts/` (`render.py` et `lib.py`). Il utilise seulement ffmpeg et Python (Pillow). Une vidéo se décrit en quelques lignes : clip, entrée, durée, zoom, centre, texte. Les chemins en tête de `lib.py` pointent vers le dossier de travail de la session : à changer pour le dossier où sont les clips.

## À confirmer par Rayane avant de publier

- L'accord de chaque client pour montrer sa bague.
- Bague gravée : la nature de la pierre rouge, et si la gravure est faite à la main. Le texte à l'écran ne dit ni l'un ni l'autre.
- Bague à halo caché : la nature de la pierre verte.
- Bague rose : la nature de la pierre. Le texte dit seulement « une pierre rose ».
- Les clips C072 et C073 (pierre rose) ont déjà servi dans une vingtaine de reels publiés : risque de répétition. Les clips C085, C088, C089 et C090 (bague gravée) n'ont jamais été publiés.
