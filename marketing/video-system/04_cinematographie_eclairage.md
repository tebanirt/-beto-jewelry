# 04 · Cinématographie et éclairage — Beto Jewelry

Référence de tournage pour les bagues, les mains et le face caméra. Rédigée le 20 déc. 2026. Elle complète `tools/video/TOURNAGE.md` (§2 et §7), sans le remplacer.

**Comment lire les étiquettes**
- **[Établi]** : fait lu dans une documentation officielle pendant cette recherche, avec le lien.
- **[Établi, extrait]** : source sérieuse, mais lue seulement dans un extrait de recherche (page bloquée ici).
- **[Hypothèse à tester]** : ma recommandation. Valeur de départ, à valider par une prise test.
- **« À vérifier dans l'app »** : je ne suis pas certain que l'iPhone 17 Pro Max ou la version actuelle de l'app le propose ainsi.

**Trois défauts des images actuelles, et leur cause**
1. **Or pâle** : l'or est un miroir. Il est pâle quand ses reflets sont surexposés, ou quand il reflète du gris. Voir §2.3 et le montage B.
2. **Bande grise en haut de l'image** : le plateau noir brillant reflète la boîte à lumière placée derrière. Voir §2.4.
3. **Bague trop petite** : objectif trop large ou téléphone trop loin. Voir §2.1.

---

## 1. Réglages de l'app Blackmagic Camera

Les options citées existent dans la fiche technique officielle de l'app [Établi] : https://www.blackmagicdesign.com/products/blackmagiccamera/techspecs

### 1.1 Format, cadence et obturateur

Toujours **4K, « Enable Vertical Video » activé**. Le reel sort en 1080 × 1920 : le 4K permet de recadrer jusqu'à 2 fois sans perte.

| Cadence | Quand | Obturateur | Angle |
|---|---|---|---|
| 24 i/s | plateau tournant, plans « film » de la bague | **1/60 s** | 144° |
| 30 i/s | mains, face caméra, tout ce qui montre une personne | **1/60 s** | 180° |
| 60 i/s | seulement pour ralentir au montage (éclats, écrin) | **1/120 s** | 180° |

- Choisir une seule cadence par montage. Mélanger 24 et 30 i/s donne des saccades. [Hypothèse à tester]
- **Pourquoi 1/60 s et non 1/48 ou 1/50 à 24 i/s** : au Québec, le courant est à 60 Hz, donc les lampes pulsent 120 fois par seconde. Une pose de 1/60 s ou de 1/120 s contient un nombre entier de pulsations : pas de scintillement. À 180° en 24 i/s, la pose est de 1/48 s et ne se synchronise pas avec le 60 Hz. [Établi, extrait] RED : https://www.red.com/red-101/flicker-free-video-tutorial · ProVideo Coalition : https://www.provideocoalition.com/flicker-everywhere/
- `TOURNAGE.md` §7.4 dit « 1/50 s à 24 i/s » : c'est la règle des pays à 50 Hz. Ici, on garde 1/60 s, comme le dit déjà son §7.2 bis.2.
- Dans l'app : « Shutter Measurement » en vitesse, « Flicker Free Shutter Based On » à **60 Hz**. [Établi]

### 1.2 ISO, balance des blancs, mise au point

- **ISO** : le plus bas que l'objectif choisi propose. La plage dépend du modèle et de l'objectif (ISO 21 à 5472 selon la fiche). [Établi] S'il manque de lumière, on rapproche une lampe, on ne monte pas l'ISO. En Apple Log, l'ISO minimal proposé peut être plus élevé : à vérifier dans l'app.
- **Balance des blancs** : manuelle, **5 600 K, teinte 0**, « Lock White Balance on Record » activé. L'app va de 2 500 à 10 000 K, teinte de −50 à +50. [Établi] Carte grise 3 secondes au début de chaque prise. On ne réchauffe jamais la balance pour « dorer » l'or : ça fausse aussi la pierre.
- **Mise au point** : manuelle. « Focus Assist » en mode *Peaking*, couleur rouge. [Établi] Faire le point sur la table de la pierre. L'app garde trois réglages de point pour passer de l'un à l'autre en douceur (rack focus). [Établi]
- **Stabilisation** : « Off » sur trépied. [Établi pour l'option]

### 1.3 Exposer un diamant sans le brûler

Outils de l'app [Établi] : zébras réglables de 75 à 100 %, fausses couleurs, histogramme rouge-vert-bleu avec témoin d'écrêtage par canal.

Méthode [Hypothèse à tester] :
1. Zébras à **95 %**. Baisser l'exposition jusqu'à ce que le métal n'ait plus de zébras. Seuls des points minuscules sur la pierre peuvent en garder.
2. Passer les zébras à **80 %** un instant : le grand reflet doux de l'or ne doit pas être rayé. S'il l'est, l'or sortira pâle.
3. Histogramme : rien de collé au bord droit. Pour une pierre de couleur, aucun canal seul ne doit écrêter (le rouge pour une pierre rose, le bleu pour une bleue) : sinon la teinte change.
4. Un éclat brûlé de la taille d'une tête d'épingle est normal. Une facette entière blanche ne l'est pas.

En Apple Log, les zébras sont moins fiables que les fausses couleurs et l'histogramme, selon un formateur. [Établi, extrait, avis d'un seul auteur] Avec une LUT d'affichage, ce que mesurent les zébras est à vérifier dans l'app.

### 1.4 ProRes ou HEVC, Apple Log ou Rec.709

- **ProRes 422 HQ** pour les bagues : le HEVC lisse les petites facettes (constat de `TOURNAGE.md` §7.2 bis).
- **HEVC** pour le face caméra et les longues prises. Selon Apple, un fichier ProRes pèse jusqu'à 30 fois plus qu'un fichier HEVC, et il faut au moins 10 % de stockage libre. [Établi] https://support.apple.com/en-us/109041
- **Poids** : environ 5 Go par minute en 4K à 24 i/s (`TOURNAGE.md`) ; environ 6 Go à 30 i/s et 12 Go à 60 i/s selon SanDisk. [Établi, extrait] Une bague complète : 10 à 20 Go.
- **ProRes 4K à 60 i/s** : seulement sur un disque externe d'au moins 220 Mo/s ; 440 Mo/s pour 120 i/s. [Établi, Apple] Sans disque : 60 i/s en HEVC, débit « Max ».
- **Rec.709 par défaut.** L'image est finie à la prise : la couleur de la pierre vue à l'écran est celle du fichier. C'est le bon choix pour les reels du quotidien.
- **Apple Log 2 pour les plans « pub »** à fort contraste (fond noir, éclats). Apple annonce une gamme de couleurs plus large que l'Apple Log. [Établi, extrait] https://www.apple.com/newsroom/2025/09/apple-announces-final-cut-camera-2-0/ Le Log garde plus de détail dans les éclats, mais il exige la LUT neutre et un étalonnage dans DaVinci. Sans ce travail, l'image est grise. Toujours comparer avec la vraie pierre.

### 1.5 Scintillement : lampes et plateau

- Tester chaque lampe à son réglage le plus faible, à 1/120 s : si des bandes défilent, garder la lampe à 50 % ou plus et l'éloigner au lieu de la baisser. [Hypothèse à tester ; les DEL bon marché scintillent selon RED]
- Éteindre le plafonnier et toute lumière intégrée au plateau.
- **Éclat ou scintillement ?** Arrêter le plateau. Si la luminosité pulse encore, c'est la lampe ou l'obturateur. Si tout est stable, ce sont les facettes : c'est voulu.

---

## 2. Cinématographie des bijoux

### 2.1 Macro : quel objectif

Objectifs de l'iPhone 17 Pro [Établi, extrait] https://www.apple.com/iphone-17-pro/specs/ : principal 24 mm ƒ/1,78 ; ultra grand-angle 13 mm ƒ/2,2 (mode macro) ; téléobjectif **4x, 100 mm, ƒ/2,8** ; 8x, 200 mm, par recadrage du capteur.

- **Utiliser le 4x.** Le mode macro (0,5x) oblige à coller le téléphone à 2 ou 3 cm : il bloque la lumière, se reflète dans le métal et déforme la bague.
- **Distance minimale du 4x** : Apple ne la publie pas. À mesurer une fois : régler le point à 0.00 (minimum) dans l'app, avancer le trépied jusqu'à ce que la table de la pierre soit nette, puis marquer le sol avec du ruban. À vérifier dans l'app.
- **Cadre** : la bague sur **60 à 80 % de la largeur**. Pour la pierre seule : recadrage de 2 fois au montage, pas plus. Le 8x recadre déjà le capteur : à tester contre le 4x recadré.
- **Profondeur de champ** : à cette distance, la zone nette fait quelques millimètres, et l'ouverture de l'iPhone est fixe. Trois leviers : reculer et recadrer ; placer la face importante parallèle au téléphone ; centrer la pierre sur l'axe du plateau pour qu'elle reste dans la zone nette. [Hypothèse à tester]

### 2.2 Le diamant : brillance, feu, scintillation

Définitions du GIA [Établi] https://www.gia.edu/diamond-cut/diamond-cut-basic-overview :
- **Brillance** : les reflets de lumière blanche. Elle se voit le mieux en lumière diffuse.
- **Feu** : la lumière blanche séparée en couleurs. Il se voit en inclinant la pierre sous des projecteurs.
- **Scintillation** : les points de lumière qui s'allument quand la pierre, l'observateur ou la lumière bouge, plus le motif de zones claires et sombres. Ce motif demande du contraste.

Ce que ça implique [Hypothèse à tester, déduite de ces définitions] :
- **Une grande lumière douce seule rend le diamant plat.** Chaque facette est un petit miroir. Si tout ce qui l'entoure est blanc, toutes les facettes reflètent du blanc : plus de zones sombres, plus de motif, une pierre laiteuse.
- **Le feu demande de petites sources dures.** Une petite lampe envoie chaque couleur dans une direction précise. Avec une grande source, les couleurs se recouvrent et redonnent du blanc.
- **Les éclats demandent du mouvement** : le plateau qui tourne, ou une petite lampe qu'on déplace lentement.
- **Plus fort ne veut pas dire plus d'éclat.** Monter la puissance d'une lumière diffuse brûle l'image sans créer un seul éclat. Ce qui compte : la petite taille de la source, sa distance (80 à 100 cm) et le noir autour.

### 2.3 L'or reflète ce qui l'entoure

- **Or blanc et platine** : il faut un dégradé du blanc au noir. Tout blanc autour : un métal plat, sans forme. Tout noir : une bague noire.
- **Or jaune** : la couleur apparaît dans les reflets de surfaces **blanches**, exposés modérément. Il pâlit s'il est surexposé ou s'il reflète du gris. Remède : cartons blancs près de la bague, exposition baissée de ⅓ à ⅔, vêtements noirs.
- **Or rose** : le plus fragile. Une ampoule chaude qui traîne le fait virer à l'orange. Toutes les lampes à 5 600 K, IRC 95 ou plus.
- **Cartons noirs** (remplissage négatif) : ils dessinent des lignes sombres qui donnent le volume. **Cartons blancs** : ils ouvrent les zones bouchées. Le diffuseur adoucit le bord des reflets.

### 2.4 Supprimer la bande grise

Le plateau brillant renvoie vers l'objectif ce qui se trouve derrière lui, à la même hauteur angulaire que le téléphone. Trois remèdes [Hypothèse à tester] :
1. Un carton noir de 30 × 40 cm, debout, 15 cm derrière le plateau.
2. Monter la boîte à lumière au-dessus de 45°.
3. Cadrer plus serré : le haut du plateau sort du cadre.

### 2.5 Mouvement et angles

- **Le plateau tourne, le téléphone reste fixe.** Vitesse : **2 tours par minute ou moins**. Calcul : à 2 tours/min et 1/60 s, le bord d'une bague qui remplit 70 % du cadre bouge d'environ 3 pixels pendant la pose ; à 6 tours/min, d'environ 8 pixels, et les facettes deviennent floues.
- **Trois quarts** (30° au-dessus, bague tournée de 45°) : le plan qui montre à la fois la pierre et le jonc.
- **Profil** à hauteur du jonc : il montre le panier, le halo caché, la hauteur de la pierre.
- **Dessus** : la forme et les proportions de la pierre.

---

## 3. Huit montages d'éclairage

Toutes les valeurs sont des **points de départ [Hypothèse à tester]**. Notation en horloge, vue de dessus : la bague au centre, **le téléphone à 6 h**. Les hauteurs se mesurent depuis le dessus du plateau.

**Base commune**, sauf mention contraire : objectif 4x à sa distance minimale ; 4K vertical ; ProRes 422 HQ ; Rec.709 ; 24 i/s ; 1/60 s ; ISO au minimum de l'objectif, jamais plus de 100 ; 5 600 K, teinte 0 ; plateau à 2 tours/min ; velours noir 30 cm derrière. « Boîte » : boîte à lumière de 60 × 60 cm avec sa toile. « Petite lampe » : DEL de poche (type VL49) ou lampe d'un second téléphone, sans diffuseur.

### A. Or blanc et platine
- **Schéma** : boîte à 12 h–1 h, derrière et au-dessus ; cartons noirs à 3 h et 9 h ; carton blanc à 5 h.
- **Boîte** : à 45 cm de la bague, 40 cm de haut, inclinée à 45° vers le bas.
- **Cartons** : deux noirs de 20 × 30 cm, debout, à 10 cm ; un blanc de 10 × 15 cm sous l'objectif, à 15 cm.
- **Petite lampe** : une, à 10 h, à 80 cm, 30° au-dessus, pour la pierre.
- **Téléphone** : 10° au-dessus de la pierre.

### B. Or jaune
- **Schéma** : boîte à 11 h ; cartons **blancs** à 4 h et 8 h ; une bande noire à 9 h.
- **Boîte** : à 50 cm, 45 cm de haut, 45°.
- **Cartons** : deux blancs de 20 × 30 cm à 12 cm ; une bande noire de 3 × 30 cm à 10 cm, pour une seule ligne sombre.
- **Petite lampe** : à 2 h, 80 cm, 35°.
- **Exposition** : −⅓ à −⅔. Zébras à 80 % : aucun sur le grand reflet de l'or.

### C. Or rose
- **Schéma** : boîte à 12 h, presque à la verticale ; cartons blancs à 3 h et 9 h ; noir derrière seulement.
- **Boîte** : à 45 cm, 50 cm de haut, 60°.
- **Cartons** : deux blancs de 20 × 30 cm à 15 cm.
- **Petite lampe** : à 1 h, 90 cm, 35°.
- **Règle** : plafonnier éteint, carte grise à chaque prise, exposition −⅓. Comparer l'écran avec la vraie bague.

### D. Diamants blancs : feu et éclats
- **Schéma** : noir partout (cartons à 3 h, 9 h et derrière) ; trois petites lampes à 10 h, 12 h et 2 h ; boîte très faible à 12 h.
- **Petites lampes** : à 80–100 cm, 30 à 45° au-dessus, espacées d'au moins 25 cm. Jamais de face.
- **Boîte** : à 70 cm, 50 cm de haut, à 25 % de sa puissance. Elle sert seulement à dessiner le métal.
- **Variante** : plateau arrêté, une petite lampe déplacée à la main sur un arc de 20 cm en 4 secondes.
- **Caméra** : **60 i/s, 1/120 s**, ISO du minimum à 200. Zébras à 95 % : seulement des points.

### E. Pierres de couleur
- **Schéma** : boîte à 12 h–1 h ; une petite lampe à 2 h ; carton blanc à 6 h ; noirs à 3 h et 9 h.
- **Boîte** : à 45 cm, 40 cm de haut, 45°, IRC 95 ou plus.
- **Petite lampe** : à 80 cm, 40°, pour entrer par la couronne.
- **Carton blanc** : 10 × 15 cm sous l'objectif, à 12 cm, pour éclairer le bas de la pierre.
- **Fond** : noir ou gris neutre. Jamais un fond coloré, qui teinte les reflets.
- **Exposition** : −⅓ à −⅔, histogramme par canal surveillé. La teinte à l'écran doit être celle de la vraie pierre.

### F. Bague à la main (annulaire seulement)
- **Schéma** : boîte à 10 h ; carton blanc à 3 h ; petite lampe à 1 h, derrière.
- **Boîte** : à 70 cm de la main, 50 cm plus haut, 45°. Lumière douce pour la peau.
- **Carton blanc** : 30 × 40 cm à 30 cm.
- **Petite lampe** : à 100 cm, 45°, pour les éclats.
- **Fond** : tissu sombre et mat, 50 cm derrière.
- **Caméra** : objectif **2x** à 40–50 cm, ou 4x à sa distance minimale ; **30 i/s, 1/60 s** (ou 60 i/s, 1/120 s pour ralentir) ; ISO du minimum à 400. Exposer pour la peau.
- **Geste** : la main bascule de 10 à 15°, en 2 secondes par sens. Jamais à l'auriculaire, jamais sur un gant.

### G. Pub de luxe sur fond sombre
- **Schéma** : une fente de lumière à 1 h ; une petite lampe à 11 h ; noirs à 3 h, 9 h et derrière.
- **Fente** : la boîte masquée par deux cartons noirs, ouverture de 10 × 60 cm, à 40 cm, 35 cm de haut, 30°. Elle trace un seul long reflet sur le jonc.
- **Petite lampe** : à 100 cm, 30° au-dessus.
- **Fond** : plateau noir brillant, carton noir de 30 × 40 cm 15 cm derrière (voir §2.4).
- **Caméra** : **Apple Log 2** avec la LUT neutre à l'affichage ; exposition −⅔ à −1 ; plateau à 1 ou 2 tours/min.

### H. Produit clair et minimaliste (site, carrousels)
- **Schéma** : lumière du dessus ; boîte à 9 h ; deux bandes noires à 3 h et 9 h ; petite lampe à 2 h.
- **Lumières** : le dessus de la boîte PULUZ, ou une boîte à 12 h à 50 cm de haut ; une boîte à 9 h, à 40 cm, 30 cm de haut.
- **Bandes noires** : 3 × 20 cm, à 8 cm de la bague, juste hors cadre. Sans elles, le métal se fond dans le fond clair.
- **Petite lampe** : à 80 cm, 40°, pour garder la pierre vivante.
- **Fond** : carton mat couleur sable.
- **Caméra** : 30 i/s, 1/60 s. Le fond reste sous 90 % aux zébras : clair, mais pas brûlé.

---

## 4. Préréglages à enregistrer dans l'app

L'app permet d'enregistrer, d'importer et d'exporter des préréglages. [Établi, extrait] L'emplacement du menu est à vérifier dans l'app.

| Réglage | 1. Plateau noir macro | 2. Mains | 3. Face caméra | 4. Ralenti 60 i/s |
|---|---|---|---|---|
| Résolution | 4K vertical | 4K vertical | 4K vertical | 4K vertical |
| Cadence | 24 i/s | 30 i/s | 30 i/s | 60 i/s |
| Obturateur | 1/60 s | 1/60 s | 1/60 s | 1/120 s |
| Anti-scintillement | 60 Hz | 60 Hz | 60 Hz | 60 Hz |
| Codec | ProRes 422 HQ | ProRes 422 HQ | HEVC, débit Max | HEVC, débit Max (ProRes avec disque externe) |
| Espace couleur | Rec.709 | Rec.709 | Rec.709 | Rec.709 |
| ISO | minimum, jamais plus de 100 | minimum à 400 | minimum à 640 | minimum à 200 |
| Balance des blancs | 5 600 K, teinte 0, verrouillée | idem | idem | idem |
| Objectif | 4x | 2x | 2x, à 1–1,5 m | 4x |
| Mise au point | manuelle, peaking rouge | manuelle, peaking rouge | autofocus sur le visage | manuelle, peaking rouge |
| Zébras | 95 % | 90 % | 90 % | 95 % |
| Histogramme | affiché | affiché | affiché | affiché |
| Stabilisation | Off | Off | Off | Off |
| Repères | 9:16, tiers | 9:16, tiers | 9:16, tiers | 9:16, tiers |

Variante « pub » du préréglage 1 : Apple Log 2 et LUT d'affichage activée. Le préréglage 4 demande deux fois plus de lumière que le 1 : rapprocher les lampes plutôt que monter l'ISO. Le face caméra reprend l'installation de `TOURNAGE.md` §7.1.

---

## 5. Liste de contrôle : une bague en 15 minutes

**Avant de filmer (3 min)**
- [ ] Bague lavée : eau tiède savonneuse, brosse douce **sous** la pierre, rinçage, chiffon sans peluches.
- [ ] Poussière soufflée à la poire. Vérifier à l'écran, en 4x, avant d'enregistrer.
- [ ] Aucune trace de doigt : pince ou gants de coton. Jamais une bague enfilée sur un gant.
- [ ] Plateau essuyé (microfibre et alcool), vitesse lente, bague **centrée sur l'axe**, tenue par un point de cire invisible.
- [ ] Plafonnier éteint. Carton noir derrière le plateau. Rien de coloré autour.
- [ ] Préréglage chargé, 60 Hz, mode avion, espace libre vérifié.
- [ ] Carte grise 3 secondes.

**Les 10 plans (10 min)**
1. Tour complet de face, à hauteur de la pierre (30 s).
2. Trois quarts, 30° au-dessus, demi-tour (15 s).
3. Profil à hauteur du jonc (15 s).
4. Pierre serrée, plateau en marche, 60 i/s (10 s).
5. Vue de dessus (10 s).
6. Griffes et panier, serré (10 s).
7. Passage du point : du jonc à la pierre (8 s).
8. Plateau arrêté, petite lampe qui bouge, 60 i/s (10 s).
9. Bague tenue entre les doigts ou portée à l'annulaire, 30 i/s (10 s).
10. Écrin qui s'ouvre, 60 i/s (8 s).

**Après (2 min)**
- [ ] Revoir chaque plan à 100 % : point, poussière, zébras sur le métal, bande grise.
- [ ] Jamais à l'écran : l'auriculaire, le site ou le produit d'une autre marque, un numéro de certificat, une gravure de client, le reflet de Rayane.
- [ ] Noter la pièce en une ligne (forme, métal, pierre) et envoyer les originaux.

---

## Sources et limites de la recherche

- Lues en entier : fiche technique Blackmagic Camera, page Apple « About Apple ProRes on iPhone », page du GIA sur la taille du diamant.
- Lues en extrait seulement : fiche technique de l'iPhone 17 Pro, communiqué Apple sur l'Apple Log 2, tutoriels RED et ProVideo Coalition sur le scintillement, chiffres de SanDisk.
- Non vérifié : la distance minimale de mise au point du 4x, l'ISO minimal par objectif, le comportement des zébras avec une LUT. Aucune des valeurs du §3 n'a été testée sur le plateau de Rayane.
