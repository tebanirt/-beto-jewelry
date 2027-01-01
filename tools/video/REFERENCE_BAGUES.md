# Plan de référence : vidéos de bagues finies (« noir et or »)

Demandé le 1er janvier 2027, à partir de la vidéo « Chaque bague est unique » (6 bagues, 23 s). **C'est la qualité minimale de toute vidéo de bague finie, avec le même étalonnage.** En dessous, on ne publie pas.

L'outil : `beto_look.py` (python3, numpy, opencv-python-headless, ffmpeg).

```bash
python3 beto_look.py PLAN.mov sortie.mp4 --preset glove --start 0.15 --dur 3.7     # cadre la bague tout seul, étalonne, contrôle
python3 beto_look.py --check sortie.mp4                                            # contrôle seul : PASS / FAIL
python3 beto_look.py --lut mat_cool beto.cube                                      # LUT pour DaVinci Resolve ou CapCut (couleur globale seulement)
```

## 1. Tourner

Réglages lus dans les fichiers du plan préféré (marquise tenue dans le gant noir) :

| Réglage | Valeur | Pourquoi |
|---|---|---|
| Appareil | iPhone 17 Pro Max, objectif 48 mm, Blackmagic Camera | |
| Fichier | 4K vertical, ProRes 422 HQ 10 bits, 24 i/s, Rec.709 | assez de pixels pour recadrer de 1,5 fois sans perdre de netteté |
| ISO | 54 (jamais plus de 100) | pas de grain dans le noir |
| Obturateur | 1/120 s (72°) | netteté pendant le mouvement ; 1/60 s (144°) sur le plateau |
| Blanc | 5 450 K, teinte 10, **verrouillé, le même à chaque séance** | les plans du plateau étaient à 4 900 K et 5 600 K : c'est ce qui a demandé le plus de correction |
| Fond | noir et mat | tout le reste disparaît |

- Mise au point manuelle sur la table de la pierre. Le plan préféré est flou de 21,7 à 23,6 s : vérifier à 100 % avant de changer de bague.
- Bague, gant et plateau sans poussière ni trace.
- La bague est tenue entre les doigts, jamais enfilée sur un doigt du gant.

## 2. Choisir le plan

1. Mesurer la netteté de la bague et garder seulement les secondes nettes.
2. Bague entière dans le cadre, du début à la fin, avec au moins 2 % de marge de chaque côté.
3. Pas de reflet de Rayane, pas de marque d'un autre joaillier, pas d'initiales ni de date gravée.
4. Accord du client vérifié. Jamais une bague pas encore offerte.

## 3. Étalonner (dans cet ordre)

| Étape | Gant noir (`glove`) | Plateau, 4 900 K (`mat_cool`) | Plateau, 5 600 K (`mat_warm`) |
|---|---|---|---|
| 1. Cadrer | zoom 1,47 puis 1,55 | zoom 1,40 puis 1,47 | zoom 1,42 puis 1,49 |
| 2. Poussières | fibres fondues dans le noir | non | non |
| 3. Balance des blancs (bleu, vert, rouge) | 1,055 · 1,00 · 0,99 | 0,955 · 0,985 · 1,045 | 1,14 · 1,00 · 0,98 |
| 4. Point noir, gamma | 4,5 %, 0,93 | 16 %, 0,88 | 12 %, 0,90 |
| 5. Contraste (courbe en S), saturation | 0,16, 1,06 | 0,16, 1,08 | 0,16, 0,97 |
| 6. Lumière sur la bague | bords jusqu'à -62 % | pareil | pareil |
| 7a. Pierre (masque) | dominante -72 %, lumière +10 %, blancs adoucis | pareil | pareil |
| 7b. Or (masque) | couleur +34 % | pareil | pareil |
| 8. Netteté (bague seulement) | contour 0,42 ; contraste local 0,22 ; détail 0,55 | pareil | pareil |

Mesuré sur l'ovale : la luminosité du fond passe de 19 % à 2,4 %.

**Honnêteté (brief §10, « sans changer la teinte des pierres »)** : l'étape 7a retire la dominante jaune de l'éclairage sur une pierre incolore (E).
- **Jamais sur un diamant de couleur** : option `--colour-stone`.
- Jamais pour prouver la couleur d'une pierre à un client : lui montrer le plan brut et le certificat.
- Pas d'autre retouche : ni pierre agrandie, ni griffe redressée, ni éclat ajouté.

## 4. Monter

- Un plan de bague dure 2,5 à 3,8 s, avec un léger zoom avant (environ 5 %). Le meilleur plan ouvre la vidéo.
- Au moins 4 bagues différentes. Coupes sur le temps de la musique.
- Textes en Bodoni Moda et Jost, sous la bague, jamais par-dessus. Durée de lecture : règle du brief §10.
- Fin : la bague en haut, le logo, « Consultation gratuite », betojewelry.com.
- Export : 1080 × 1920, H.264, environ 18 Mb/s, Rec.709, -14 LUFS quand il y a du son.

### Chansons à la mode
1. Choisir une chanson qui monte cette semaine (flèche dans Instagram), disponible pour notre compte, et noter son tempo.
2. Monter sur ce tempo : `60 / BPM` = un temps ; une bague = 4 temps.
3. Exporter **sans musique** (nom `APP_…`). La chanson s'ajoute dans l'app : c'est ce qui rattache le reel à la chanson. Intégrée au fichier, elle devient un « son original », perd cet effet et peut être coupée.
4. Dans l'app, faire glisser la chanson pour que la première coupe tombe sur un temps fort : les autres suivent.
5. Noter la chanson dans `social_reels.notes` et comparer à 72 h, à accroche égale.

**Ce que disent nos chiffres (60 reels)** : une bague seule à la première image fait passer 75 à 98 % des gens. Les meilleurs (241, 212, 209 vues) commencent par une question ou une phrase. Donc : belle image **et** accroche, jamais l'image seule.

## 5. Contrôler avant d'envoyer

`--check` doit donner PASS partout : bords à 12 % de luminosité ou moins, 4 % de blanc brûlé au maximum, netteté de 39 ou plus, marge de 2 %. (Mesuré le 1er janv. 2027 : nos plans nets font de 40 à 69, les secondes floues de 30 à 37.) Puis regarder chaque plan à l'œil, à taille réelle.

## 6. Monter d'un cran (par ordre d'effet pour le prix)

1. **Bloquer la mise au point et le téléphone** (gratuit) : pied fixe, main gantée appuyée.
2. **Deux lumières** (presque gratuit) : une grande lumière douce pour l'or, une petite lampe nue à 30-60° sur le côté pour les feux du diamant. Bouger lentement la petite lampe.
3. **Décoller la bague du plateau** : support fin ou pince, pour effacer la texture.
4. **Même blanc à chaque fois** : carte grise filmée 3 secondes au début.
5. **Objectif macro** (environ 200 $, plus l'étui) : la bague remplit le cadre sans recadrer.
6. **Ralenti** : 60 i/s au 1/120 s, joué à 24 i/s. Plateau à 2 tours par minute ou moins.
7. Filtre polarisant : pas maintenant, il peut éteindre les petites pierres.
