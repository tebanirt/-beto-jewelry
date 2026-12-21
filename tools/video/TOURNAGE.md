# Guide de tournage : ce que Rayane filme, ce que l'agent vidéo en fait

Mis en place le 12 nov. 2026, à partir de l'étude de marché (`DONNEES.md` §9). Le but est de faire beaucoup de contenu avec peu de temps de tournage. Un tournage de 15 minutes doit donner :
- 3 à 5 reels ;
- un carrousel ;
- les photos du site ;
- des variantes de pub.

## 1. Chaque matin : la banque du jour

La tâche programmée « Banque de vidéos à filmer — Beto Jewelry » envoie chaque jour à 7 h 18 une notification au téléphone de Rayane. Elle contient :
- 6 à 8 plans à filmer (moins de 20 minutes en tout) ;
- une phrase à dire face caméra ;
- les points à raconter dans un message vocal.

Le thème change chaque jour :

| Jour | Thème |
|---|---|
| Lundi | L'établi en POV |
| Mardi | Éducatif |
| Mercredi | Vitrine d'une pièce finie |
| Jeudi | Confiance, face caméra |
| Vendredi | Parcours client |
| Samedi | Montréal et émotion |
| Dimanche | Le paiement en 3 étapes et la date limite de la saison |

## 2. Pour chaque pièce finie (10 à 15 min, avant la remise)

**Matériel du studio produit** (décidé par Rayane le 15 nov. 2026 ; les prix sont à vérifier au moment d'acheter)
1. **Plateau tournant motorisé**, lent et silencieux, avec un dessus en velours noir. On en trouve sur Amazon.ca (par ex. « Inovat 8" Ultra-Quiet Motorized Rotating Display Stand »).
2. **Fond noir mat** : un velours noir, qui absorbe la lumière, derrière et sous le plateau.
3. **Lumière** :
   - un panneau DEL avec diffuseur, pour le métal ;
   - deux petites lampes DEL sans diffuseur, pour l'éclat des pierres ;
   - 5 600 K, et un IRC de 95 ou plus, pour que la couleur des pierres reste vraie.
4. **Trépied** avec une pince pour le téléphone, et un petit bras pour filmer d'en haut.
5. Tout-en-un, plus cher : la GemLightbox Mini de GemIQ (1 299 $ en promotion, 1 999 $ au prix courant, sur gemiq.com le 15 nov. 2026). C'est une boîte blanche avec un plateau intégré, plutôt pour les photos de catalogue. Le fond noir, lui, colle mieux au style de la marque.

**Réglages de l'app Blackmagic Camera** (gratuite, sur l'App Store)
- **Vertical video** activé : sinon, l'app filme à l'horizontale ou baisse la résolution.
- 4K à 30 i/s, ou 60 i/s pour ralentir l'éclat au montage.
- **Shutter 180°** (1/60 à 30 i/s, 1/120 à 60 i/s), avec l'anti-scintillement réglé à **60 Hz** (le courant au Canada) : les lampes DEL ne clignotent pas à l'image.
- **ISO le plus bas possible** : on ajoute de la lumière plutôt que de monter l'ISO, sinon l'image devient granuleuse.
- **Balance des blancs fixe** : 5 600 K, ou automatique avec « verrouiller à l'enregistrement ».
- **Mise au point manuelle**, verrouillée sur la pierre.
- Espace couleur **Rec.709**, pas Apple Log ni HDR : sinon, voile blanc et travail de couleur en plus.
- Sources : guide Blackmagic Camera de Silent Eye (Patreon), forum Blackmagic Design.

**Gros plans en Apple Log 2 + DaVinci Resolve** (demandé par Rayane le 17 nov. 2026 : voir la LUT pendant le tournage, puis faire la couleur dans DaVinci)
- Blackmagic Camera : Color Space **Apple Log 2** ; codec ProRes 422 HQ (ou HEVC 10 bits si l'espace manque) ; 4K ; 24 i/s avec obturateur **1/60** (144°, sans scintillement sur le courant à 60 Hz) ; 60 i/s à 1/120 pour les ralentis ; ISO le plus bas ; balance des blancs fixe ; mise au point manuelle avec focus peaking ; zébras à 95 % ; stabilisation coupée sur trépied.
- Réglages vérifiés sur le téléphone de Rayane le 17 nov. : **Obturation sans scintillement basée sur 60 Hz** (l'app était à 50 Hz, le réglage européen), Mesure obturateur en Vitesse, **Activer la vidéo verticale**, balance des blancs et teinte en manuel, exposition en manuel, données d'emplacement et téléversement Blackmagic Cloud coupés. HEVC plutôt que ProRes : seulement 16 Go libres sur l'iPhone ce jour-là.
- LUT : une LUT **Apple Log 2 → Rec.709** (pas une LUT Apple Log : les couleurs de base diffèrent), importée dans LUTs > Import LUT, **Display LUT activé**, **Record LUT to Clip désactivé** : l'écran montre l'image corrigée, le fichier reste en Log pour DaVinci. Depuis le 18 nov. : `luts/Beto_AppleLog2_Rec709_neutre_33.cube` (voir §7.2 bis.2).
- DaVinci Resolve : sur un nœud, Color Space Transform, entrée Apple Log 2 / Apple Log 2, sortie Rec.709 / Gamma 2.4 (si la version ne propose pas Apple Log 2 : la même LUT sur le nœud). Timeline verticale 2160 × 3840, 24 i/s.
- **À m'envoyer : l'export de DaVinci (Rec.709)**, pas le fichier Log : le moteur de montage ne lit pas encore le Log (voir §7.4). Toujours comparer la couleur des pierres à l'écran avec la vraie pierre.

**Sans ce matériel** (téléphone seul)
- 4K à 60 i/s, ralenti à 240 i/s pour l'éclat, **vidéo HDR désactivée**.
- Mise au point et exposition verrouillées par un appui long sur l'écran, et un trépied.
- Une fenêtre à 90°, avec un rideau voilé comme diffuseur, et une petite lampe DEL pour faire briller les pierres.

**Liste de plans**
1. Le tour complet de la bague, sur un plateau tournant près de la fenêtre (15 s).
2. Le gros plan des griffes et du profil (10 s).
3. Le ralenti de la bague qui tourne entre les doigts (10 s).
4. La bague portée **à l'annulaire, jamais à l'auriculaire**, et jamais sur un doigt du gant noir (10 s).
5. L'ouverture de l'écrin, au ralenti (8 s).
6. Deux photos à plat sur fond neutre, de face et de profil (pour le site et les carrousels).
7. Le rendu CAD de la même bague, en capture d'écran ou en animation MatrixGold.
8. La réaction du client à la remise, **seulement avec son accord écrit**.

**À ne jamais filmer**
- Le reflet de Rayane dans une vitre.
- Un écran qui montre le site ou le produit d'une autre marque.
- Un numéro de certificat IGI lisible.
- La gravure personnelle d'un client.

## 3. Ta voix

L'étude montre que les comptes de bijoutiers qui racontent (la voix du fondateur sur des images de l'atelier) ont beaucoup plus de vues que les vitrines muettes. La voix rassure aussi, et la confiance est ce qui fait réserver.

**Message vocal (30 à 45 s)**
- Enregistré avec l'app Dictaphone ou WhatsApp, dans une pièce calme.
- Raconte avec tes mots : ce que tu fais aujourd'hui, pour qui (sans nom), pourquoi c'est spécial.
- Pas besoin de texte lu : un seul essai suffit, je coupe les hésitations.

**Face caméra (15 s, une prise)**
- Une question en accroche (« Tu sais pourquoi on appelle ça un sertissage cathédrale ? »), puis la réponse en une phrase.

L'agent monte la voix sur tes plans, ajoute les sous-titres en français et la musique dessous. Instagram peut doubler la vidéo en anglais automatiquement (traductions Meta AI, à activer dans l'app).

**Bon dosage par semaine**
- 2 à 3 face caméra ;
- 3 à 4 messages vocaux ;
- les plans de l'établi tous les jours.

## 4. Comment m'envoyer les fichiers

- Dans le dossier Google Drive **« Beto — Banque vidéo »** (compte betojewlz@gmail.com), sous-dossier « 00 · À trier ». L'agent trie lui-même : voir `BANQUE.md`. La liste de ce qu'il faut filmer est dans `LISTE_A_FILMER.md`.
- Tant que ce Drive est plein (15 nov. 2026), dans le chat Claude.
- Les vidéos **originales** : jamais une capture d'écran ni une vidéo déjà publiée avec un filigrane.
- Dis-moi en une ligne de quelle pièce il s'agit (forme, métal, pierre). Je n'invente rien sur une pièce.

## 5. Ce que l'agent en fait (automatique)

**Retouche des photos**
- Détourage de la bague (`cutout.py`, modèle BiRefNet).
- Fond aux couleurs de la marque, reflet et ombre douce.
- La bague elle-même n'est jamais modifiée.

**Reels**
- Accroche dans la première seconde, puis une montée (3 ou 4 raisons, étapes ou détails), puis l'appel à l'action « Consultation gratuite — lien en bio ».
- Motion design : typo géante, texte qui passe derrière la bague, compteurs, explicatifs.
- Musique Mixkit dans le fichier. Une version `_APP` sans musique, coupée au tempo d'une chanson à la une, que Rayane publie dans l'app avec la chanson.

**Formats**

| Format | Part |
|---|---|
| Histoire d'atelier avec ta voix | 35 % |
| Vitrine produit | 20 % |
| Face caméra | 15 % |
| Éducatif | 15 % |
| Parcours client | 10 % |
| Paiement en 3 étapes | 5 % |

**Banque d'images (Mixkit)**
- Seulement des gens et de l'émotion (demandes en mariage, mariages, hiver), en noir et blanc, comme ingrédient.
- Jamais le sujet principal ni une bague en gros plan.
- Jamais présentée comme Montréal ou comme nos clients.

**Ailleurs**
- Les mêmes plans servent aux photos du site, aux carrousels et aux pubs. Les changements de pub ou de budget sont seulement proposés à Rayane.

## 6. Ce qui reste à Rayane

- Publier le reel normal du jour (version `_APP`) avec la chanson à la une que l'agent lui indique, à 17 h 10, et l'épingler si demandé (environ 1 minute dans l'app).
- Télécharger des pistes Epidemic Sound (forfait Business, comptes reliés) et les envoyer dans le chat ou dans « 11 · Musique Epidemic Sound ».
- Donner les modalités exactes des plans de paiement avant toute vidéo qui en parle (voir `DONNEES.md` §9 pour les règles du Québec).

## 7. Les deux installations de tournage (16 nov. 2026)

Décision de Rayane du 16 nov. 2026 : le contenu passe avant la formation en sertissage (voir `docs/business-ops-brief.md` §8quinquies). Rayane filme ; l'agent vidéo et l'équipe marketing font le montage. Deux installations fixes, à monter en 2 minutes grâce à des marques au sol (ruban adhésif sous le trépied, la chaise et les pieds des lampes).

Matériel déjà en main (confirmé par Rayane le 16 nov. 2026) :
- **iPhone 17 Pro Max** : mode macro, téléobjectif 4x (100 mm) et 8x (200 mm), Apple Log 2, ProRes RAW, 4K à 120 i/s (en ProRes, seulement sur un disque externe) ;
- trépied JOILCAN 68″ avec télécommande Bluetooth ;
- micro DJI Mic Mini 2 (le récepteur se branche directement dans le port USB-C de l'iPhone) ;
- une boîte à lumière pour photo de produits, avec lumière intégrée et fonds (Amazon, environ 60 $) ;
- **2 Ulanzi VL49 RGB** et un **plateau tournant motorisé JAYEGT** (commande Amazon livrée le 22 nov. 2026, capture d'écran envoyée par Rayane le 20 déc.) : ne plus les mettre dans un panier.

Réglages iPhone communs :
- Réglages > Appareil photo > Enregistrement vidéo : 4K. **Vidéo HDR désactivée** (sinon, voile blanc).
- Toutes les lumières à la même température. Plafonnier éteint, jamais une fenêtre dans le dos.
- Mise au point et exposition verrouillées (appui long sur l'écran). L'app gratuite Blackmagic Camera permet aussi de bloquer la balance des blancs.
- Une prise test de 5 secondes avant de commencer : cadrage, son, reflets.

### 7.1 Face caméra (vidéos explicatives)

Placement :
- Téléphone **à hauteur des yeux**, en vertical, objectif **2x** (visage plus naturel qu'en 1x), à environ 1 à 1,5 m.
- Lumière principale : une boîte à lumière (softbox) à 45° d'un côté, un peu au-dessus des yeux, à environ 1 m du visage.
- Deuxième boîte de l'autre côté, beaucoup plus faible, ou un mur blanc pour déboucher les ombres.
- Fond : l'établi ou l'atelier, à 1,5 à 2 m derrière Rayane, avec une petite lampe chaude allumée pour la profondeur.
- Micro pincé à 15 à 20 cm sous le menton, réduction de bruit activée.

Réglages Blackmagic Camera pour le face caméra (22 nov. 2026, après une capture de Rayane où les réglages avaient bougé : 16:9, 72°, 3350 K, 1x) :

| Réglage | Valeur |
|---|---|
| Format | 4K, **vidéo verticale activée** (l'écran ne doit plus afficher 16:9) |
| Images par seconde | **24** (pas 23,98) |
| Obturateur | mesure en vitesse, **1/60 s** (144°), anti-scintillement **60 Hz**. À 72° (1/120 s), le mouvement saccade |
| ISO | le plus bas possible, viser 50 à 100 ; ajouter de la lumière plutôt que monter l'ISO |
| Balance des blancs | **5600 K**, teinte 0, avec des lampes lumière du jour |
| Objectif | **2x (48 mm)** pour le visage ; 4x (100 mm) pour les bagues (§7.2 bis.2) |
| Espace couleur | **Rec.709** pour le face caméra : le fichier s'envoie tel quel, sans DaVinci. Apple Log 2 seulement pour les bagues sur le plateau |
| Codec | ProRes 422 HQ si 20 Go ou plus sont libres, sinon HEVC |
| Divers | stabilisation coupée sur trépied, données d'emplacement coupées, micro DJI branché |

Pendant la prise :
- Regarder l'objectif, pas l'écran.
- Pas de texte lu. Une carte avec 3 mots-clés, collée juste sous le téléphone.
- Structure : une question en accroche, 2 ou 3 points, puis une phrase de fin (« Réserve ta consultation gratuite, le lien est dans ma bio »).
- 15 à 45 secondes. Une prise ratée, on recommence depuis l'accroche.

### 7.2 Bagues finies (le plateau « vitrine »)

Placement :
- La bague sur un plateau tournant motorisé, vitesse lente, tenue par une cire de musée transparente.
- Fond noir brillant (plexiglas noir) pour les reels ; carton mat couleur sable, proche du fond des photos du site, pour les photos du site.
- Une boîte à lumière au-dessus et un peu derrière la bague : grand reflet doux sur le métal.
- Une ou deux **petites lumières dures** (point lumineux, sans diffuseur) sur le côté et derrière, à la hauteur de la pierre : ce sont elles qui font briller les facettes quand la bague tourne.
- Des cartons noirs sur les côtés : lignes sombres dans le métal, pour que l'or ait l'air d'or et non d'un blanc plat.
- Un grand carton noir percé d'un trou pour l'objectif, devant la bague : il cache le téléphone et Rayane dans les reflets.
- Téléphone sur trépied, à la hauteur de la pierre ou un peu au-dessus. À tester sur l'iPhone 17 Pro Max : le mode macro (très près de la bague) contre le téléobjectif 4x à quelques dizaines de centimètres. Le 4x déforme moins la bague et laisse de la place pour éclairer.

Avec la boîte à lumière (Amazon) :
- Elle sert pour les photos du site (fond clair ou sable) et comme lumière douce.
- Sa lumière intégrée est diffuse : elle fait peu briller les pierres. Ajouter une petite lumière dure par une ouverture ou sur le côté.
- Fond noir de la boîte pour les reels. Bague au centre, loin des parois : sinon, les coins et les coutures de la boîte se reflètent dans le métal.
- Vérifier la couleur des pierres de couleur à l'écran contre la vraie pierre : une lumière bon marché peut fausser les teintes.

Réglages et règles :
- Balance des blancs bloquée en lumière du jour (environ 5600 K). La teinte des pierres de couleur (rose, jaune, bleu, vert) ne doit jamais changer.
- Exposition un peu sous la normale, pour que les éclats ne deviennent pas des taches blanches.
- Nettoyer la bague (chiffon microfibre, poire à air) juste avant : la macro montre chaque trace de doigt.
- Manipuler avec des gants de coton, mais **jamais une bague enfilée sur un doigt de gant**, et **jamais à l'auriculaire** (règle de Rayane). Bague portée : seulement à l'annulaire.
- Les plans à faire sont ceux du §2.

### 7.2 bis Le maximum de détail (leçons du premier clip, 17 nov. 2026)

Mesuré sur le clip C015 : la bague occupait environ 29 % de la largeur de l'image (620 pixels sur 2 160). Pour un gros plan de la pierre, il fallait donc zoomer 2 à 2,5 fois au montage, et la résolution se perd au-delà de 2 fois. Le détail vient de la prise, pas du montage :
- **Remplir l'image à la prise** : la bague à 60-80 % de la largeur pour les plans larges, et une prise séparée encore plus serrée pour la pierre. Essayer le 4x (100 mm) ; s'il ne fait pas la mise au point, reculer un peu jusqu'à ce qu'il la fasse.
- **Codec ProRes 422 HQ** plutôt que HEVC. Le HEVC (environ 36 Mb/s pour ce clip) lisse les petites facettes. Le ProRes 422 HQ s'enregistre dans l'iPhone, mais il prend environ 5 Go par minute en 4K : libérer de l'espace avant de tourner. Le ProRes RAW, et le plein capteur (Open Gate), demandent un disque SSD externe : c'est une dépense, la décision revient à Rayane.
- **Plateau plus lent**, s'il se règle : à 1/60 s, les facettes restent plus nettes quand la pierre tourne lentement.
- **Zébras à 95 %** : de dos, le jonc était brûlé. Baisser la lumière ou l'exposition d'environ ⅓ jusqu'à ce que les zébras disparaissent du métal (quelques éclats sur la pierre, c'est normal).
- Le fond est un plateau en plastique noir : son grain est normal, on ne le traite pas au montage (règle de Rayane : rien qui touche la qualité de la bague).
- **Instagram** : Paramètres > Qualité des médias > **Importer en qualité maximale**, activé. Sans ce réglage, l'app envoie parfois une version plus légère.

### 7.2 bis.1 Montage du plateau avec le matériel actuel (vidéo de Rayane, 18 nov. 2026)

Ce que montre la vidéo :
- **Boîte à lumière PULUZ à Rayane** : intérieur argenté, bandeau DEL en haut, ouverture sur le dessus.
- **Plateau tournant prêté** : **noir**, en plastique (correction de Rayane, 18 nov.). Fond et sol de la boîte déjà noirs ; seuls les côtés sont argentés.
- **Lumière annulaire prêtée** : sur un bras.
- **Support de téléphone** sur trépied, et gants noirs.

Montage proposé, sans rien acheter :
1. **Fond** : déjà noir. Le plateau noir sortait gris et texturé dans C015 parce que son plastique un peu brillant renvoie la lumière des côtés argentés et du haut. Correctifs :
   - exposer pour l'or ;
   - poser des cartons noirs sur le **bas** des côtés argentés, sous la hauteur de la bague. Le haut reste argenté pour les reflets du jonc.
2. **Métal** : garder la lumière du haut de la boîte allumée. Les parois argentées donnent les reflets doux et longs qui rendent l'or doré.
3. **Diamant** :
   - **Ne pas mettre l'anneau en face de la bague** : il se reflète en cercle dans la table de la pierre, et la lumière devient plate.
   - **Pour les éclats** : l'anneau sur le côté ou derrière, assez bas et éloigné ; ou mieux, une petite lampe dure (lampe de poche d'un autre téléphone, ou VL49), à hauteur de la pierre.
4. **Reflets** : un carton noir derrière la bague, juste hors du cadre. Il donne des lignes sombres dans le métal (l'or a l'air d'or) et empêche la paroi argentée de blanchir la pierre.
5. **Téléphone** : par l'ouverture de devant, sur le trépied, à hauteur de la pierre ou un peu au-dessus. La bague doit remplir de 60 à 80 % de la largeur.
6. **Carte grise** : 3 secondes au début de chaque prise, posée à la place de la bague.

Avec la boîte à lumière, les boîtes NEEWER du §7.2 ter deviennent optionnelles : la boîte fait déjà la lumière douce. Le plus utile à acheter : un dessus de plateau en velours noir, ou un plateau à soi, 2 petites lampes dures et une carte grise (environ 70 à 90 $).

### 7.2 bis.2 Réglages Blackmagic Camera pour le plateau bague (18 nov. 2026)

| Où | Réglage |
|---|---|
| Format | 4K (2160 × 3840), **vidéo verticale activée**, 24 i/s |
| Codec | **Apple ProRes 422 HQ** si au moins 20 Go sont libres (environ 5 Go par minute). Sinon HEVC, à la qualité la plus haute proposée |
| Espace couleur | **Apple Log 2** |
| Obturateur | mesure en vitesse, **1/60 s**, anti-scintillement **60 Hz** |
| ISO | le plus bas possible |
| Balance des blancs | sur la carte grise (auto une seule fois, puis verrouillée), **teinte 0**. Toutes les lumières à la même température |
| Exposition | manuelle. Exposer pour l'or. **Zébras à 95 %** : seuls les éclats de la pierre peuvent les toucher, jamais le métal |
| Mise au point | manuelle, **focus peaking** activé, sur la table de la pierre |
| Objectif | **4x** si la mise au point se fait, sinon 2x en se rapprochant. Jamais 0,5x (déformation) |
| Stabilisation | coupée (trépied) |
| LUT | `Beto_AppleLog2_Rec709_neutre_33.cube` importée, **affichage de la LUT activé**, **LUT gravée dans le clip désactivée**. Le fichier reste en Log pour DaVinci |
| Divers | données d'emplacement et Blackmagic Cloud coupés. iPhone en mode avion, luminosité de l'écran au maximum |

À chaque prise :
1. Carte grise 3 secondes, posée à la place de la bague.
2. Bague **centrée sur l'axe du plateau** : elle reste nette et cadrée pendant le tour.
3. Deux tours complets, à la vitesse lente.
4. Une prise par angle : de face, de trois quarts, de profil à hauteur de la pierre, un peu au-dessus. Puis une prise serrée sur la pierre.

### 7.2 ter Ton propre plateau de tournage, sur Amazon.ca (17 nov. 2026, à acheter par Rayane)

Le plateau tournant et la lumière du clip C015 sont prêtés par le sertisseur. Liste proposée, vue sur Amazon.ca le 17 nov. 2026. **Vérifier le prix et le logo Prime sur la page avant d'acheter** : les prix bougent. La décision d'achat revient à Rayane.

| Rôle | Produit (Amazon.ca) | Prix vu | Pourquoi |
|---|---|---|---|
| Plateau tournant, dessus en velours noir | [Inovat 8", ultra silencieux, velours noir](https://www.amazon.ca/Inovat-Direction-Motorized-Rotating-Collectible/dp/B077NHHKW3) | à vérifier | Le velours absorbe la lumière : fond noir mat, sans la texture grise du plastique. |
| Ou plateau à dessus miroir noir, 3 vitesses | [Plateau 138 mm, miroir noir, 2, 4 ou 6 tours/min](https://www.amazon.ca/Motorized-Rotating-Turntable-Photography-Adjustable/dp/B0FCB8Y3FX) | à vérifier | Reflet de la bague dans le miroir (look « reflet »). La vitesse lente (2 tours/min) garde les facettes nettes. |
| Petites lumières dures (les éclats) | [ULANZI VL49, 5 500 K, IRC 95+, ×2 ou 3](https://www.amazon.ca/ULANZI-2000mAh-Mounts-Charging-Mobile/dp/B07YSF3X8K) | environ 23 $ chacune | Des points lumineux font scintiller le diamant. |
| Grande lumière douce (le dégradé du métal), **optionnelle avec la boîte PULUZ** | [NEEWER NK103, 2 boîtes de 60 × 60 cm, bicolores, IRC 95](https://www.amazon.ca/NEEWER-2900K-7000K-Photography-Continuous-NK103/dp/B0DX9NH1SG) | environ 156 $ | Longs reflets doux sur l'or jaune. |
| Carte grise 18 %, blanche et noire | [JJC 10 × 8 po](https://www.amazon.ca/Gray-JJC-Exposure-Photography-Calibration/dp/B07B2SRPSZ) | environ 21 $ | Balance des blancs et exposition exactes au début de chaque prise. |
| Fond en velours noir | [Velours noir 70 × 100 cm](https://www.amazon.ca/Photography-Backdrops-Professional-Reflective-Background/dp/B0C8N1ZMP6) | environ 11 $ | Derrière et sous le plateau : noir uniforme. |

À compléter sans Amazon : des cartons noirs et blancs (Dollarama) pour contrôler les reflets, et de la cire de musée pour tenir la bague. Total d'environ 230 à 260 $ avant taxes, selon le plateau choisi.

### 7.3 Matériel recommandé (prix vus le 16 nov. 2026, avant taxes, à revérifier)

| Étape | Matériel | Prix indicatif | Sert à |
|---|---|---|---|
| 1 | NEEWER NK103 : 2 boîtes à lumière 60 × 60 cm, ampoules bicolores IRC 95, pieds, télécommande | 119,99 $ en solde (171,99 $ régulier), ca.neewer.com | les deux installations |
| 1 | 2 petites lampes Ulanzi VL49 (5500 K) | 33 $ chacune, boutique canadienne Ulanzi | les éclats des pierres |
| 1 | Plateau tournant motorisé, vitesse réglable | 38 à 60 $ | les tours de bague |
| 1 | Cartons noirs et blancs, cire de musée (la boîte à lumière fournit déjà des fonds) ; plexiglas noir en option | quelques dizaines de dollars (DeSerres, quincaillerie) | reflets et fonds |
| 2 | Amaran 100d S, utilisée sans diffuseur comme point lumineux puissant | 189 $ (Vistek) | éclats plus nets, ralenti à 240 i/s |
| 3 | **Sony a6700** (boîtier), piste proposée par Rayane le 16 nov. 2026 | environ 1 800 $ (Aden Camera) | stabilisation intégrée, viseur, 4K à 120 i/s, S-Cinetone et S-Log3 en 10 bits |
| 3 | Objectif Sigma 18-50 mm f/2.8 DC DN (monture Sony E) | 730 à 830 $ (AVShop.ca, Aden Camera) | face caméra et atelier |
| 3 | Objectif Sigma 70 mm f/2.8 DG DN Macro Art (monture Sony E) | environ 706 $ (Kamerastore) | gros plans de griffes et de pierres |

Notes :
- Avec l'iPhone 17 Pro Max, l'étape 3 n'est pas pressée : la caméra apportera surtout le flou d'arrière-plan des vrais objectifs et une vraie macro avec de l'espace pour la lumière.
- Moins cher que l'a6700 : la Sony ZV-E10 II (1 399,99 $ sur sony.ca), sans stabilisation intégrée, sans viseur et limitée à 4K à 60 i/s.
- L'objectif Sony E 30 mm Macro (349,99 $) coûte moins cher, mais il faut être à 2 ou 3 cm de la bague : l'objectif bloque la lumière. Le 70 mm laisse de la place pour éclairer.
- GemLightbox (boîte de photo pour bijoutiers, environ 900 à 3 700 $ US) : simple, mais donne un look catalogue sur fond blanc. Le plateau ci-dessus coûte beaucoup moins cher et donne le look sombre et cinéma de la marque.
- Téléprompteur : pas au début (le texte lu sonne faux). Si un jour : le NEEWER X12 fonctionne avec l'iPhone seulement en objectif 2x (focale de plus de 28 mm).
- Payé par la société : dépense d'entreprise, taxes récupérables. Garder tous les reçus (voir le skill `beto-comptabilite`).

### 7.4 Devenir pro : de l'iPhone à la Sony a6700 (demandé par Rayane le 16 nov. 2026)

Ce qui rend une vidéo « cinéma » : la lumière, le cadrage, des mouvements lents et une couleur constante d'une vidéo à l'autre. Le Log ne fait pas ça tout seul : il donne seulement plus de marge pour travailler la couleur après coup.

**Étape 1 : iPhone + Blackmagic Camera (gratuit), 4 semaines, une compétence par semaine**
1. **Exposition.** 24 ou 30 i/s ; vitesse d'obturation au double (1/50 s à 24 i/s, 1/60 s à 30 i/s) ; ISO au plus bas ; zébras ou fausses couleurs pour ne jamais brûler les éclats ; balance des blancs fixée en kelvins.
2. **Lumière.** Lumière principale, débouchage, contre-jour. « Négatif » : un carton noir du côté sombre du visage pour plus de relief.
3. **Mouvement.** Mouvements lents et réguliers (plateau tournant, travelling), premier plan dans le cadre, règle des tiers, repères de cadrage 9:16 de l'app.
4. **Couleur.** Le même rendu sur toutes les vidéos. L'iPhone 17 Pro Max de Rayane filme en **Apple Log 2** (dans l'app Blackmagic Camera). Test de départ : la même bague, sous la même lumière, 10 s en mode normal puis 10 s en Apple Log 2. L'agent règle la conversion en comparant les deux, avant toute publication en Log.

**Étape 2 : Sony a6700, quand les 4 semaines sont faites et que la demi-journée de tournage hebdomadaire tient**
- Commencer en **S-Cinetone** : un rendu cinéma directement à la sortie de la caméra, sans étalonnage.
- Passer au **S-Log3** une fois la lumière maîtrisée. Exposer un peu au-dessus de la normale (sinon, du bruit), et toujours appliquer une LUT. Sur l'a6700, la LUT importée sert seulement à prévisualiser : elle n'est pas gravée dans la vidéo, le montage l'applique.
- Bagues : vérifier, sur chaque vidéo en Log, que la couleur des pierres est la même que dans la réalité (règle : la teinte des pierres ne change jamais).

**Côté montage (agent vidéo)**
- Le moteur de montage convertit aujourd'hui la vidéo HDR (HLG) de l'iPhone. **Il ne lit pas encore le Log** : la conversion avec la LUT officielle (Apple Log ou S-Log3) est à ajouter avant le premier tournage en Log, sinon l'image sort grise et délavée.
- Les fichiers Log (surtout ProRes) sont très lourds : prévoir l'espace de stockage (Google Drive plein le 16 nov. 2026).

## 8. Le plateau Beto : décor, lumière, angles et plans à réutiliser (28 nov. 2026)

Demande de Rayane (28 nov.) : « trouver le meilleur décor… pour les face cam et le contenu, plan complet : background, lumière, résultat espéré, ce qui marche le mieux… quels B-roll je dois avoir obligatoirement… tous les angles possibles ». Base : nos chiffres (`REGLES_CONTENU.md` §1 et §11), l'étude des créateurs du 28 nov. et des guides de tournage (NEEWER, Synthesia, Percify, U.S. Chamber of Commerce ; Photigy et Creative COW pour l'éclat des pierres ; National Jeweler pour l'atelier).

### 8.1 Ce qui marche, d'après nos données et l'étude

- **Un visage et une voix dès 0 s**. Nos reels avec un humain, un avis lu ou un mythe démonté sont sautés par 49 à 55 % des gens ; une bague seule, par 80 à 98 %. Les comptes qui percent (James Ly, les histoires de clients à plusieurs millions de vues) parlent à la caméra, en son original.
- **Le décor ne crée pas les vues** : c'est l'accroche et l'idée. Le décor sert à 3 choses : la **confiance** (on voit un vrai joaillier dans un vrai lieu), la **reconnaissance** (le même décor à chaque vidéo devient la signature de la marque), et la **qualité perçue**, qui garde les gens quelques secondes de plus.
- **Un décor simple et profond** bat un décor chargé : un fond à 1,5 ou 2 m, une lampe allumée dans le cadre, une séparation de lumière entre la personne et le fond.

### 8.2 Deux décors fixes, toujours les mêmes

**Décor A, « le bureau » (confiance et luxe)** : pour les explications, les avis lus, les prix, les histoires de clients. C'est le lieu où le client te rencontrera.
- Fond **foncé et chaud**, jamais noir pur : un mur ou une toile anthracite, brun ou taupe, à 1,5 à 2 m derrière toi. Le noir pur fait disparaître les cheveux et les épaules. Exception (choix de Rayane, 20 déc. 2026) : une toile noire sur support, avec un contre-jour obligatoire ; conditions et matériel au §8.9.
- Dans le cadre, flous : **une lampe chaude allumée** (la lumière d'ambiance qui donne la profondeur), **un plateau de velours avec 3 ou 4 bagues ou pierres**, une petite plante, et un objet de marque (l'écrin Beto ou un petit logo, jamais au centre).
- Toi assis, coudes sur une table ou un bureau sombre, les mains visibles (tu peux montrer une bague pendant que tu parles).

**Décor B, « l'établi » (savoir-faire)** : pour la fabrication, les détails techniques, les opinions de joaillier.
- L'établi en arrière-plan ou de côté : outils, chalumeau, loupe, microscope, plateaux de pierres. Ranger 80 % de l'établi, garder 4 ou 5 outils reconnaissables.
- Une lampe d'établi allumée dans le cadre.
- Tu peux être debout ou assis, une pièce ou un outil à la main.

Les deux décors gardent la **même couleur et la même lumière** d'une vidéo à l'autre : c'est ce qui donne l'air « établi » dont parle le brief.

### 8.3 La lumière du face caméra (4 lumières, du plus important au moins important)

| Lumière | Où | Rôle | Avec quoi |
|---|---|---|---|
| 1. Principale | Boîte à lumière à 45° de ton visage, un peu au-dessus des yeux, à environ 1 m | Un visage net et doux | Softbox (NEEWER NK103 du §7.3), réglée en 5600 K |
| 2. Débouchage | De l'autre côté, faible ; ou un carton blanc ou un mur blanc | Adoucir l'ombre, garder du relief | Carton blanc (Dollarama) ou 2e softbox au plus bas |
| 3. Contre-jour | Derrière toi, en hauteur, du côté opposé à la principale, vers ta tête et tes épaules | Te détacher du fond foncé : c'est ce qui fait « pro » | Petite lampe VL49 |
| 4. Fond | Une petite lumière chaude dirigée sur le mur, plus la lampe dans le cadre | La profondeur, le côté chaleureux et luxe | Lampe d'ambiance chaude (2700 K) + au besoin une VL49 avec filtre chaud |

- Balance des blancs bloquée à **5600 K** : la lampe chaude du fond paraît dorée, ton visage reste naturel.
- Plafonnier éteint, jamais de fenêtre dans le dos. Une fenêtre de côté peut servir de lumière principale le jour, mais elle change avec la météo : la softbox donne le même rendu à chaque tournage.
- Pas de lumière annulaire de face : elle aplatit le visage et se reflète dans les yeux et les lunettes.

### 8.4 Tous les angles (une séance = plusieurs angles du même contenu)

| # | Angle | Objectif | À quoi il sert |
|---|---|---|---|
| 1 | Face caméra principal, hauteur des yeux, des épaules au-dessus de la tête, yeux au tiers supérieur | 2x | La voix et le visage dès 0 s (format E) |
| 2 | Deuxième angle de trois quarts, plus large (un 2e téléphone, même ancien) | 1x | Couper d'un angle à l'autre toutes les 3 à 5 s : le rythme sans effets |
| 3 | Vue du dessus, sur la table : tes mains, la bague, le croquis, la loupe | 1x ou 2x, sur un bras | Montrer ce dont tu parles, sans couper ta voix |
| 4 | Gros plan sur la bague ou la pierre | 4x ou macro | Les détails (§7.2) |
| 5 | Par-dessus ton épaule, sur l'écran MatrixGold | 1x | Le rendu 3D en 48 h (notre mécanisme) |
| 6 | Point de vue du client (téléphone tenu à hauteur de poitrine) : entrer au bureau, recevoir l'écrin | 0,5x ou 1x | Le spectateur se met à la place du client |
| 7 | Toi qui marches en ville (Montréal, l'hiver, la rue du bureau) | 1x, en suivant ou de face | L'identité : « Rayane en ville » est notre meilleure pub |
| 8 | L'établi en gros plan : chalumeau, lime, polissage | 2x ou macro | Le savoir-faire, les transitions |

Règle simple : à chaque tournage face caméra, garder **l'angle 1 et l'angle 3** en même temps. Le reste se fait en séances de plans (§8.5).

### 8.5 Les plans à avoir obligatoirement (à filmer une fois, réutilisés des dizaines de fois)

Chaque plan : 10 à 15 s, stable, en 2 ou 3 angles. Ils servent de fin de vidéo, de transition, de preuve et de première image pour les pubs.

| # | Plan | Réutilisé dans |
|---|---|---|
| 1 | **L'écrin Beto qui s'ouvre**, la bague qui brille | Fins, appels à l'action, pubs, histoires (H) |
| 2 | **La bague glissée à l'annulaire** (mains seulement, jamais l'auriculaire) | Boucles (A), avant le oui (F), pubs |
| 3 | **Toi qui examines une pierre à la loupe** (visage et loupe) | Confiance, explications (E), mythes |
| 4 | **Une pince qui pose un diamant** sur un plateau ; des pierres de formes différentes alignées | Comparaisons (D), formes, carats |
| 5 | **Le rendu 3D qui tourne**, enregistré directement depuis l'ordinateur (pas filmé à l'écran) | « Ton design en 3D en 48 h », histoires |
| 6 | **Ton croquis à la main** qui devient le rendu 3D | Histoires (H), POV (C) |
| 7 | **La cire et la fonte** (chez la fonderie, avec son accord) | Fabrication, avant le oui (F) |
| 8 | **Le sertissage au microscope** (avec l'accord du sertisseur) | Savoir-faire, ralentis |
| 9 | **Le polissage** (la roue, l'éclat qui apparaît) | Transitions, révélations |
| 10 | **Le plateau tournant** (déjà en place, §7.2) | Boucles produit (A) |
| 11 | **Le certificat IGI et l'inscription laser** à la loupe (numéro flouté au montage) | Confiance, labo contre naturel |
| 12 | **L'accueil au bureau** : la porte, la poignée de main, le café (une personne de dos, jamais un client sans accord) | Histoires, pubs « consultation gratuite » |
| 13 | **Toi en ville** : marcher, entrer dans l'immeuble du bureau, l'hiver | Pubs, présentation, identité |
| 14 | **Les tailles comparées sur la main** (1, 2 et 3 ct, à l'annulaire) | Comparaisons (D), questions « laquelle ? » |
| 15 | **La remise** : le sac ou l'écrin tendu, une réaction (accord écrit du client) | Fin des histoires, avis |
| 16 | **L'éclat au stylo lumineux** : arc-en-ciel sur la pierre, dans le noir | Premières images, accroches |
| 17 | **Tes réactions courtes** : sourire, hochement, « wow », sourcil levé (2 s chacune) | Mèmes (G), réponses aux commentaires |

Ordre de tournage proposé : une demi-journée pour les plans 1 à 6, 10, 11, 14, 16 et 17 (au bureau et sur le plateau) ; une sortie pour 7 à 9 (fonderie et sertisseur) ; une marche de 20 minutes pour 12 et 13.

### 8.6 Ce que ça coûte (proposition, l'achat reste à Rayane)

- **Version à 0 $** : le bureau tel quel, une lampe que tu as déjà dans le cadre, la fenêtre de côté comme lumière principale, un carton blanc en débouchage, l'iPhone et le DJI Mic. Ça suffit pour commencer cette semaine.
- **Version à environ 150 à 250 $** : softbox (si les NEEWER ne sont pas déjà achetées), une petite lampe VL49 pour le contre-jour, une lampe d'ambiance chaude, un plateau en velours pour les bagues, un bras pour la vue du dessus, une toile de fond foncée si le mur du bureau ne convient pas.
- La caméra Sony (§7.4) n'est pas nécessaire maintenant : la lumière et le décor comptent plus que la caméra.

### 8.7 Le résultat attendu, honnêtement

- **Ce que le décor change** : un look reconnaissable et plus haut de gamme, plus de confiance, et quelques secondes de plus regardées. Objectif mesurable : faire passer le taux de saut des reels face caméra **sous 65 %** (nos meilleurs actuels : 49 à 55 %), et le temps regardé au-dessus de 5 s.
- **Ce qu'il ne change pas** : une mauvaise accroche reste une mauvaise accroche. Les vues viennent d'abord de l'idée et de la première phrase (`REGLES_CONTENU.md` §10 et §11).
- **Le vrai gain des plans à réutiliser** : une fois la banque faite, chaque nouvelle explication de 30 s ne demande que l'angle 1 (5 minutes de tournage), et le montage pioche dans les 17 plans. C'est ce qui permet de tenir 3 reels par jour sans refaire une séance à chaque fois.

### 8.8 Panier face caméra pour une carte de 100 $ (20 déc. 2026, à acheter par Rayane)

Demande de Rayane (20 déc.) : les liens des fonds et de tout le matériel face caméra, le moins cher possible, pour une carte de 100 $, sur Amazon Prime. Prix lus sur Amazon.ca le 20 déc. 2026 vers 23 h 30, avant taxes. Le logo Prime n'était pas visible à la lecture : « expédié par Amazon » veut dire admissible à Prime en temps normal, à vérifier sur la page. Une carte de 100 $ couvre 86,97 $ avant taxes (TPS et TVQ).

| Priorité | Rôle | Produit (Amazon.ca) | Prix lu | Expédition |
|---|---|---|---|---|
| 1 | Lumière principale | [EMART, boîte à lumière 16 × 16 po, ampoule 85 W 3000-6000 K, télécommande, pied 65 po](https://www.amazon.ca/dp/B0BGPSLDLJ) | 59,99 $ | Amazon |
| 1 (autre choix) | Lumière principale | [Skytex, boîte à lumière 16 × 16 po, ampoule 85 W 2700-6400 K](https://www.amazon.ca/dp/B0C3GZ4S74) | 59,99 $ | Amazon |
| 2 | Contre-jour (tête et épaules) | [Ulanzi VL49](https://www.amazon.ca/dp/B07YSF3X8K) | 23,62 $ | Amazon |
| 3 | Fond foncé et chaud | [Kate 5 × 7 pi, brun vintage](https://www.amazon.ca/dp/B08Q7RG7W5) | 31,25 $ | Amazon US, livraison gratuite |
| 3 (autre choix) | Fond | [Kate 5 × 7 pi, gris abstrait](https://www.amazon.ca/dp/B08BY88CJZ) | 31,73 $ | Amazon US, livraison gratuite |
| 4 | Lampe chaude dans le cadre | [SEENSINY, lampe de table 11 po, blanc chaud](https://www.amazon.ca/dp/B0DGLHSPND) | 18,99 $ | Amazon |
| Hors budget | Support de fond | [EMART, support en T 8,5 × 5 pi](https://www.amazon.ca/dp/B07S1R54YL) | 51,99 $ | Amazon |

- **Panier A (recommandé sans boîte à lumière en main)** : EMART + VL49 = 83,61 $, soit 96,13 $ taxes incluses. Le fond reste le bureau, avec une lampe déjà en main.
- **Panier B (avec une boîte à lumière en main, ou une fenêtre de côté)** : fond Kate brun + VL49 + lampe = 73,86 $, soit 84,92 $ taxes incluses.
- Au Dollarama, environ 10 $ : un carton mousse blanc (débouchage), des crochets adhésifs et des pinces pour accrocher la toile au mur. La toile arrive pliée : la passer à la vapeur.

### 8.9 Fond noir sur support (choix de Rayane, 20 déc. 2026)

Rayane (20 déc.) : il n'a pas de structure pour tenir un fond, veut un fond noir, la qualité avant le prix, et accepte de dépasser la carte de 100 $.

**Verdict** : le noir convient au face caméra et donne la même signature que les reels de bagues, à trois conditions (sources lues en extraits : forum DVinfo et guide Maxima LED sur la séparation ; forum DPReview et The Lens Lounge sur les tissus).
1. Un **contre-jour** sur la tête et les épaules (VL49), sinon les cheveux foncés se fondent dans le noir. Pas de haut noir.
2. De la **distance** : Rayane à 1,2 à 1,5 m devant la toile, la boîte à lumière tournée pour ne pas éclairer la toile. Une toile noire qui ne reçoit pas de lumière ne montre pas ses plis.
3. Un tissu **mat et épais**. Le velours est le meilleur noir, mais les velours d'Amazon.ca sont mal notés (3,9 sur 5) : amélioration possible plus tard avec du velours noir au mètre.

Calcul de cadrage (estimation de l'agent) : iPhone en 2x vertical à 1,2 m de Rayane, toile à 1,2 à 1,5 m derrière. Le cadre couvre environ 1 m de large et 1,8 à 2 m de haut sur la toile ; son bord supérieur est vers 2,1 à 2,2 m assis, 2,4 à 2,6 m debout. Un support de 7 pi (2,13 m) est donc trop juste : il faut 8 pi ou plus.

Prix lus sur Amazon.ca le 20 déc. 2026 vers 23 h 40, avant taxes ; tous expédiés par Amazon sauf mention.

| Rôle | Produit (Amazon.ca) | Prix lu | Note |
|---|---|---|---|
| Support (choix) | [Hemmotop Heavy Duty 10 × 8 pi, 6 pinces, sac, charge 13 lb](https://www.amazon.ca/dp/B0FRDS6JRP) | 79,99 $ | 4,4 sur 5 (1 028 avis). Sans sacs de lest : lester les pieds. |
| Support (moins cher) | [ZBWW 8,5 × 10 pi](https://www.amazon.ca/dp/B099RBVR7F) | 68,95 $ | 4,3 sur 5 (2 198 avis) |
| Support (le plus vendu, trop bas) | [EMART 10 × 7 pi, 8 pinces, 2 sacs de lest](https://www.amazon.ca/dp/B00MTF6ZVC) | 69,99 $ | 4,4 sur 5 (44 080 avis), 7 pi de haut seulement |
| Toile noire (choix) | [JINSUI 10 × 10 pi, épaisse, double face](https://www.amazon.ca/dp/B0BW8FKQQC) | 37,98 $ | 4,5 sur 5 (742 avis). Pliée en deux sur la barre : plus opaque. |
| Toile noire (autre choix) | [NEEWER 6 × 9 pi, polyester](https://www.amazon.ca/dp/B00SR28ZG4) | 35,99 $ | 4,3 sur 5 (22 352 avis) |
| Ensemble tout-en-un | [EMART, support 8,5 × 10 pi + toile noire 10 × 12 pi](https://www.amazon.ca/dp/B0F4KGXJ7Y) | 153,24 $ | Expédié par Amazon US. 35 $ de plus que support + toile séparés. |

- Fond + structure : 117,97 $, soit 135,64 $ taxes incluses.
- Le VL49 n'est plus à acheter : Rayane en a déjà deux (voir §7). Les paniers A et B du §8.8 baissent de 23,62 $ avant taxes.
- Panier complet (boîte à lumière EMART du §8.8 + support + toile) : 177,96 $, soit 204,61 $ taxes incluses.
- Fiche du support relue le 21 déc. 2026 : hauteur réglable de 88 à 243 cm, largeur de 0,8 à 3 m, sac de lest fourni. Assis, ça passe ; debout, cadrer plus serré.
- Étude complète du face caméra (21 déc. 2026) : paliers Essentiel (204,61 $ taxes incluses), Mieux (amaran 60d S + boîte parabolique 90 cm à grille + pied, 565,63 $) et Pro, placement des lumières, réglages et test go / pas go : https://claude.ai/artifact/T6igX5qFPwEBU6cbcc5EWj. Les rideaux de velours StangH (58,95 $) sont écartés pour l'instant : le vendeur annonce un léger reflet argenté.
- Test à la réception (10 secondes) : les cheveux et les épaules se détachent du noir ; la toile sort noire, sans plis ; la barre n'entre pas dans le cadre. Exposition verrouillée sur le visage (le noir trompe l'exposition automatique).
