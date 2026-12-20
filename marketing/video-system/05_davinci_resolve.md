# 05 · DaVinci Resolve : monter, étalonner et exporter un reel vertical

Référence de travail pour Rayane dans DaVinci Resolve Studio. Rédigée le 20 déc. 2026.
À lire avec `06_audio.md` (le son) et `marketing/reels-sprint/04_EDITING/editing_notes.md` (ce qui a marché au sprint).

- **Sources** : ProRes HQ 4K vertical (2160 × 3840), 24 i/s, 10 bits, Rec.709, parfois Apple Log.
- **Livraison** : 1080 × 1920 pour Instagram Reels, TikTok et YouTube Shorts.

**Étiquettes**
- **[Établi·extrait]** : page officielle, lue seulement en extrait de recherche. Aucune page n'a pu être ouverte en entier depuis cette session.
- **[Non officiel]** : forum ou blogue, même sérieux.
- **[Hypothèse à tester]** : réglage de départ, à valider sur un vrai export.
- **à vérifier** : non confirmé. Les noms de menus sont en anglais, comme dans l'app, et peuvent changer selon la version. Le manuel officiel (https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_Manual.pdf) n'a pas pu être ouvert : tous les noms de menus ci-dessous sont donnés de mémoire.

## 1. Créer le projet

1. Partir du gabarit `BETO_Reel_TEMPLATE` (section 13), puis « Save As » : `AAAAMMJJ_piece_concept` (ex. `20261220_marquise-gravee_secret`).
2. « Project Settings > Master Settings » :
   - « Timeline resolution » : Custom, **1080 × 1920** (cocher « Use vertical resolution » si la case existe).
   - « Timeline frame rate » : **24**. À régler avant d'importer : on ne peut plus le changer ensuite. Vérifier dans l'app Blackmagic Camera si les clips sont à 24,000 ou à 23,976 : la timeline doit avoir exactement la cadence des clips.
3. « Image Scaling > Mismatched resolution files » : « Scale entire image to fit ».
4. Activer « Live Save » et « Project Backups ».

Un clip iPhone qui apparaît couché se corrige par clic droit, « Clip Attributes > Image Orientation ».

## 2. Timeline verticale et gestion des couleurs

**Le zoom natif.** Dans une timeline 1080 × 1920, un clip 2160 × 3840 remplit le cadre à « Zoom 1.00 ». À « Zoom 2.00 », chaque pixel du clip correspond à un pixel de la vidéo : un gros plan sans rien agrandir. C'est la technique qui a marché au sprint. **Jamais au-dessus de 2.00** : au-delà, on invente des pixels.

**Cadrage.** Bague centrée vers 40 % de la hauteur, texte vers 74 % (sprint). Attention : `tools/video/README.md` interdit le texte dans le bas 35 %, donc sous 65 %. Les deux règles se contredisent : à trancher par Rayane en regardant un export dans l'app Instagram.

**Cas A, sources Rec.709 (le cas courant)**
- « Color science » : DaVinci YRGB.
- « Timeline color space » et « Output color space » : Rec.709 Gamma 2.4.
- Rien d'autre. Le clip est déjà dans le bon espace.

**Cas B, sources Apple Log**
- Garder le même projet. Sur chaque clip Apple Log, le premier nœud est un « Color Space Transform » : Input Color Space **Rec.2020**, Input Gamma **Apple Log**, Output Color Space **Rec.709**, Output Gamma **Gamma 2.4**, Tone Mapping « DaVinci ». [Non officiel : https://prolost.com/applelog et forum Blackmagic https://forum.blackmagicdesign.com/viewtopic.php?p=1077068 ]
- Si tout le tournage est en Apple Log : « DaVinci YRGB Color Managed », sortie Rec.709 Gamma 2.4, donne le même résultat sans nœud. [Non officiel]
- L'iPhone 17 Pro Max peut aussi enregistrer en **Apple Log 2**. Vérifier dans l'app ce qui est enregistré, et choisir « Apple Log 2 » en entrée si la version de Resolve l'offre. Ne jamais appliquer la conversion Apple Log à un clip Apple Log 2. À vérifier.

Ne jamais filmer en HDR (Dolby Vision, HLG) : c'est la cause du « voile blanc » déjà connue du studio.

## 3. Ranger les médias

**Chutiers (bins)**

| Chutier | Contenu |
|---|---|
| `01_RUSHES/AAAAMMJJ_piece` | Clips du tournage, un dossier par pièce |
| `02_SON` | `VOIX`, `MUSIQUE`, `FOLEY`, `AMBIANCE` |
| `03_GRAPHIQUES` | Vrai logo, titres, cartes de fin |
| `04_TIMELINES` | Une timeline par version : `_FR`, `_EN`, `_CLEAN`, `_APP` |
| `05_REFERENCES` | Images fixes de référence (carte grise, bague à la lumière du jour) |

**Nom d'un clip** : garder le numéro de la caméra et ajouter une description : `C085_marquise-gravee_plateau_face`.

**Mots-clés** (onglet « Metadata », champ « Keywords »), toujours les mêmes mots :
- forme : `marquise`, `ovale`, `rond`, `poire`… ;
- métal : `or-jaune`, `or-blanc`, `or-rose`, `platine` ;
- pierre : `labo-blanc`, `labo-rose`, `nature-a-confirmer`… ;
- plan : `plateau`, `macro`, `main`, `ecrin`, `cad`, `face-camera` ;
- droits : `accord-client-oui`, `accord-client-non` ;
- usage : `jamais-publie`, `deja-publie` ;
- interdit : `reflet`, `auriculaire`, `autre-marque`.

Créer trois « Smart Bins » : « Jamais publié », « Accord client oui », « Interdit ». Avant de monter, on pioche dans le premier : le sprint a montré que des clips servaient déjà dans une vingtaine de reels.

## 4. Proxys et médias optimisés

**Pas nécessaire dans le cas normal.** Le ProRes est un codec de montage : un Mac récent le lit en temps réel, et un reel fait 15 secondes.

**À utiliser seulement si** la lecture saccade (disque externe lent, ordinateur ancien), ou si les sources sont en H.265.
- D'abord le plus simple : « Playback > Timeline Proxy Resolution > Half ».
- Sinon, clic droit sur les clips, « Generate Proxy Media » en ProRes 422 Proxy, demi-résolution.
- À l'export, laisser décochée la case « Use proxy media » de l'onglet Deliver : le rendu final part toujours des originaux.

Stockage : le ProRes HQ 4K pèse plusieurs gigaoctets par minute (ordre de grandeur de 4 à 5 Go, à vérifier dans le livre blanc ProRes d'Apple). Prévoir un disque SSD externe.

## 5. Construire le récit (pages Cut et Edit)

1. **Trier dans Cut.** Regarder les clips à la suite (« Source Tape »), marquer entrée et sortie, colorer en vert ce qui est bon.
2. **Écrire avant de couper** : une phrase par plan, comme la liste de coupes du sprint (clip, entrée, durée, cadrage, texte).
3. **Poser l'accroche en premier.** L'image 1 doit déjà montrer la bague et le texte.
4. **S'il y a une voix**, la poser d'abord sur A1, couper les hésitations, puis placer les images dessus.
5. **Couper sur une grille.** Sans musique : 12 images, soit 0,5 s à 24 i/s. Avec musique : un marqueur (touche M) sur chaque temps, coupes sur les marqueurs.
6. **Durée d'un texte** : 0,7 s + 1 s par 13 caractères, jamais moins de 2 s. Trop de texte : on retire des mots, on n'accélère pas.
7. **Boucle** : la dernière image revient à la première.

La précision (rogner une image, glisser une coupe) se fait dans la page Edit.

## 6. B-roll

- La voix face caméra est sur V1, le B-roll sur V2.
- Chaque plan montre le mot qu'on entend : « halo caché » se dit sur le halo caché.
- 2 à 3,5 s par plan, jamais moins de 2 s.
- Sous un prix, seulement la bague qui correspond exactement, des pierres seules ou Rayane.
- Un seul clip large donne deux plans : plein cadre, puis « Zoom 2.00 » recentré.
- Banque d'images : seulement des gens, en noir et blanc, jamais une bague en gros plan (règle du studio).

## 7. Transitions

**Les trois permises**
1. **Coupe franche** : la règle, 9 fois sur 10.
2. **Raccord de forme** : la bague à la même place et à la même taille dans les deux plans. C'est une coupe franche bien préparée.
3. **Fondu enchaîné de 6 à 8 images**, seulement pour une ellipse de temps (rendu 3D vers bague finie).

**À éviter** : zoom flou, glitch, rotation, page tournée, fuites de lumière, reflets d'objectif ajoutés, et tout scintillement ajouté sur une pierre. Un éclat qui n'existe pas trompe sur la pierre. L'ancien moteur `pro.py` en ajoutait : à ne pas reprendre sans l'accord de Rayane.

## 8. Changements de vitesse

Règle du studio : 24 i/s, aucune image inventée.

- **Honnête** : accélérer un tour de plateau (150 à 400 %) pour raccourcir, quand on voit que c'est une accélération. On retire des images, on n'en invente pas. Revenir à 100 % sur la face de la pierre.
- **Honnête** : un vrai ralenti, filmé à 48 ou 60 i/s et lu à 24. Toutes les images sont réelles.
- **Pas honnête** : ralentir un clip filmé à 24 i/s. Resolve doit fabriquer des images (« Optical Flow », « Frame Blend »).
- **Pas honnête** : accélérer un plan qui sert à montrer comment la pierre brille. Elle scintille alors plus vite que dans la vraie vie.

Réglage : « Retime Process » sur « Nearest », jamais « Optical Flow ».

## 9. Fairlight, la base

- Pistes fixes : A1 `VOIX` (mono), A2 `MUSIQUE` (stéréo), A3 `FOLEY`, A4 `AMBIANCE`.
- Un fondu de 2 à 4 images à chaque coupe de son, pour éviter les clics.
- Cible : −14 LUFS intégré, crête vraie à −1 dBTP au plus.

Tout le détail (chaîne de la voix, niveaux, recettes) est dans `06_audio.md`.

## 10. Corriger, puis étalonner : l'ordre des nœuds

On corrige d'abord (rendre l'image juste), on étalonne ensuite (lui donner un caractère, très peu). Nœuds en série, un seul rôle par nœud :

| # | Nœud | Ce qu'on fait | Repère |
|---|---|---|---|
| 0 | `CST` | Apple Log seulement : conversion vers Rec.709 Gamma 2.4 | Section 2 |
| 1 | `BALANCE` | Balance des blancs avec « Offset », sur la carte grise filmée en début de séance | Les trois canaux de la « Parade » alignés sur le gris |
| 2 | `CONTRASTE` | « Contrast » 1,07, « Gamma » légèrement baissé (valeurs du sprint : contraste +7 %, gamma 0,97) | Métal sous 95 % à la « Waveform » ; seuls les éclats touchent 100 % |
| 3 | `SATURATION` | « Sat » de 50 à 57 (environ +14 %, valeur du sprint) | Le « Vectorscope » ne déborde pas |
| 4 | `OR` | Sélection de la teinte de l'or (« Qualifier » HSL), petite correction de teinte et de saturation | L'or à l'écran égale la bague tenue à côté de l'écran |
| 5 | `PIERRE` | Diamant blanc seulement : retirer la dominante dans les hautes lumières (« Lum vs Sat ») | Le diamant est neutre, ni bleu ni jaune |
| 6 | `FOND` | Descendre le fond noir avec « Lift » ou une courbe sur les basses lumières | Fond entre 2 et 4 % à la « Waveform », pas écrasé à 0 |
| 7 | `NETTETE` | Une seule netteté, à la taille finale : palette « Blur », « Radius » 0,48 à 0,46 | Aucun liseré clair autour du métal |

**Règles qui ne se négocient pas**
- Le nœud `PIERRE` ne s'applique **jamais** à une pierre de couleur (rose, jaune, bleu, vert, champagne). Sa couleur est ce que le client achète.
- On ne « blanchit » pas un diamant en le tirant vers le bleu.
- Aucune réduction de bruit (règle du studio) : s'il y a du bruit, il manque de la lumière au tournage.
- La netteté va au niveau de la timeline (clic droit sur le nœud graphe, mode « Timeline ») pour être appliquée une seule fois, après le recadrage.
- Les valeurs 4 à 7 sont des points de départ. [Hypothèse à tester]

Vérification finale : comparer l'image avec la vraie bague, ou avec sa photo à la lumière du jour (chutier `05_REFERENCES`).

## 11. Sous-titres

- Studio peut transcrire la voix : « Timeline > AI Tools > Create Subtitles from Audio ». La langue française et le chemin du menu sont à vérifier dans ta version. Relire chaque ligne : les noms (hidden halo, IGI, MatrixGold) sortent souvent mal.
- Deux lignes au plus, une idée par sous-titre, durée selon la règle de lecture (section 5).
- Reels et TikTok : sous-titres **gravés** dans l'image (Deliver, « Subtitle Settings > Burn into video »), aux polices de la marque.
- YouTube Shorts : on peut aussi exporter un fichier `.srt` à part.
- Toujours garder une version `_CLEAN` sans texte.

## 12. Titres : Text+ simple

Deux titres suffisent, faits en « Text+ » :
- **Phrase** : Bodoni Moda, blanc cassé, centrée, à 74 % de la hauteur.
- **Ligne du bas** : Jost, petites capitales, lettres espacées.

Animation : apparition en 6 images (opacité de 0 à 100 %), rien d'autre. Pas de rebond, pas de lettres qui volent. Les tailles exactes sont à reprendre du script du sprint (`04_EDITING/scripts/lib.py`), non relu ici.

Pour les réutiliser : glisser chaque titre réglé dans un « Power Bin ». Il reste disponible dans tous les projets.

## 13. Gabarits, sans que tout se ressemble

**À créer une fois**
- **Projet gabarit** `BETO_Reel_TEMPLATE` : chutiers, timeline 1080 × 1920 à 24 i/s, pistes audio nommées, préréglages d'export. Le garder aussi en fichier `.drp`.
- **« PowerGrades »** dans la « Gallery » : `BETO_base_709`, `BETO_base_AppleLog`, `BETO_or_jaune`, `BETO_or_rose`, `BETO_or_blanc_platine`, `BETO_fond_noir`. Un « PowerGrade » est un départ : on réajuste la balance à chaque séance.
- **Titres** dans le « Power Bin » : phrase, ligne du bas, carte de fin.

| Reste fixe | Change à chaque vidéo |
|---|---|
| Polices, place du texte, vrai logo | La première image |
| Base d'étalonnage, couleur vraie | L'accroche |
| Cadence 24 i/s, format, niveau sonore | La bague et l'angle d'ouverture |
| Carte de fin | Le rythme, l'ordre des plans, le son |

Pour une variante d'un reel gagnant : une seule chose change à la fois (règle du studio).

## 14. Exporter

### Le décalage de gamma

Le problème : un fichier paraît plus pâle ou plus foncé dans QuickTime, Safari ou sur l'iPhone que dans Resolve. La cause est l'étiquette de couleur du fichier, lue autrement par les lecteurs d'Apple. D'après le forum Blackmagic, une sortie « Rec.709 Gamma 2.4 » est étiquetée 1-2-1, « Rec.709 (Scene) » 1-1-1, et l'option « Rec.709-A » (ajoutée en version 16.2.2) existe pour s'accorder avec les lecteurs d'Apple. [Non officiel : https://forum.blackmagicdesign.com/viewtopic.php?p=561190 et https://forum.blackmagicdesign.com/viewtopic.php?p=644675 ]

Marche à suivre [Hypothèse à tester] :
1. Sur Mac : « Preferences > System > General », cocher « Use Mac display color profiles for viewers ».
2. Dans Deliver, section « Advanced Settings » : « Color Space Tag » = Rec.709, « Gamma Tag » = Rec.709-A.
3. Exporter 5 secondes avec une bague en or et un fond noir.
4. Regarder le fichier **sur l'iPhone**, à côté de Resolve. C'est l'écran du client qui compte.
5. Si l'image diffère, refaire le test avec « Gamma Tag » = Gamma 2.4 et garder le réglage le plus fidèle. Noter le résultat ici.

Les sources se contredisent sur ce sujet : seul ce test tranche.

### Réglages communs

| Réglage | H.264 (par défaut) | H.265 (à tester) |
|---|---|---|
| Format | MP4 | MP4 |
| Résolution | 1080 × 1920 | 1080 × 1920 |
| Cadence | 24 (celle de la timeline) | 24 |
| Profil | High | Main10 |
| Débit (« Restrict to ») | 16 000 à 20 000 kb/s | 10 000 à 12 000 kb/s |
| Audio | AAC, 48 kHz, stéréo, 320 kb/s | idem |
| Couleur | Rec.709, étiquette selon le test | idem |
| Autres | « Network Optimization » coché, « Data Levels » Auto | idem |

Le sprint a exporté à environ 20 Mb/s en H.264. Les débits ci-dessus sont des choix de studio [Hypothèse à tester], pas des exigences des plateformes : chaque plateforme recompresse le fichier.

### Un préréglage par plateforme

| Préréglage | Différence | Ce que dit la plateforme |
|---|---|---|
| `BETO_IG_Reels` | H.264, 18 000 kb/s | Format entre 1,91:1 et 9:16, **cadence minimale de 30 i/s**, résolution minimale de 720 pixels. [Établi·extrait : https://help.instagram.com/1038071743007909 ] |
| `BETO_TikTok` | H.264, 16 000 kb/s | Page officielle non trouvée ; la page développeur https://developers.tiktok.com/doc/content-posting-api-media-requirements existe mais n'a pas été lue. Résolution, poids et débit : à vérifier. |
| `BETO_YT_Shorts` | H.264, 18 000 kb/s, audio au débit le plus haut offert | MP4, H.264, profil High, balayage progressif, AAC-LC, 48 kHz, stéréo 384 kb/s ; 8 Mb/s recommandés en 1080p à 24, 25 ou 30 i/s, sans débit maximal imposé. [Établi·extrait : https://support.google.com/youtube/answer/1722171 ] |
| `BETO_MASTER` | ProRes 422 HQ, 1080 × 1920 | Archive, avec la version `_CLEAN` |

**Point à trancher : 24 ou 30 i/s sur Instagram.** La page d'aide d'Instagram demande 30 i/s au minimum, et la règle du studio est de garder 24 i/s sans inventer d'images. [Hypothèse à tester] Publier un reel d'essai à 24 i/s et regarder s'il est accepté et fluide. S'il pose problème, la solution propre est de **filmer à 30 i/s** les prochaines séances, pas de convertir.

Le fichier TikTok et YouTube ne porte jamais une musique permise seulement sur Instagram (voir `music_cue_sheet.md`).

## 15. Liste de contrôle du montage (12 lignes)

1. Timeline 1080 × 1920, à la cadence exacte des clips.
2. Aucun clip au-dessus de « Zoom 2.00 ».
3. L'image 1 montre la bague et l'accroche est lisible.
4. Chaque texte reste 0,7 s + 1 s par 13 caractères, au moins 2 s ; aucun plan sous 2 s.
5. Coupes franches sur la grille ou sur les temps ; aucun effet gratuit.
6. Aucune vitesse qui invente des images ; « Retime Process » sur « Nearest ».
7. Or et pierre comparés à la vraie bague ; pierre de couleur jamais corrigée.
8. Fond noir entre 2 et 4 % ; une seule netteté ; aucune réduction de bruit.
9. Texte dans la zone sûre, rien ne couvre la pierre.
10. Interdits absents : reflet de Rayane, bague à l'auriculaire, écran d'une autre marque.
11. Son à −14 LUFS, crête à −1 dBTP, musique sous licence.
12. Accord du client et nature de la pierre confirmés ; versions `_FR`, `_EN`, `_CLEAN` exportées et vérifiées sur l'iPhone.
