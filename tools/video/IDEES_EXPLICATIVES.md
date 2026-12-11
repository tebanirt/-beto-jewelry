# Idées de vidéos explicatives (voix off + animation)

Demande de Rayane (7 déc. 2026) : « chaque jour, fais 5 idées de vidéos… avec une voix off derrière que je vais choisir ».

Règles :
- Chaque fait a sa source. Rien d'inventé sur l'histoire. Une légende se dit « on raconte que ».
- Une affirmation d'une marque (ex. Tiffany qui se dit « la première ») se dit « selon Tiffany ».
- Jamais de jugement entre diamant naturel et diamant de laboratoire.
- La voix est une voix de synthèse. Elle ne parle jamais au nom de Rayane : « avec Rayane », jamais « avec moi ».
- Fin fixe : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague). Jamais F1631850 ni la suite de F1620314 et F1619438 : la réglette de pierres est sur les doigts de la cliente (`footage_rules.py`).
- Plans : codes de la table Supabase `banque_plans` (exclu = faux, les moins publiés d'abord).
- Moteur : `tools/video/explainer.py`, un script par vidéo dans `tools/video/explainers/`.
- **Voix choisie le 10 déc. 2026 : Estelle** (`--voice pocket:estelle`). Les 2 exemples (anneau européen, cathédrale) sont validés par Rayane. Les explicatives en voix Estelle sont publiées par Rayane dans l'app, avec l'étiquette IA d'Instagram (`REGLES_CONTENU.md` §0).
- Durées à varier : court (20 à 30 s), moyen (35 à 45 s), long (60 à 90 s).

---

## 8 déc. 2026

### 1. Le slogan de 4 mots
- **Accroche** : « Quatre mots écrits en 1947 décident encore de ta bague de fiançailles. »
- **Angle** : l'histoire du slogan « A Diamond Is Forever », racontée sans juger un type de pierre.
- **Points** :
  1. En 1947, la rédactrice Frances Gerety, de l'agence N.W. Ayer à Philadelphie, écrit « A diamond is forever » pour De Beers.
  2. On raconte qu'elle l'a écrit tard le soir, la veille d'une présentation (récit rapporté, à dire au conditionnel).
  3. Le slogan est dans les pubs De Beers à partir de 1948.
  4. En 1999, Advertising Age le nomme slogan du 20e siècle.
  5. Fin : « Aujourd'hui, naturel ou laboratoire, c'est toi qui choisis. »
- **Sources** : [Sotheby's](https://www.sothebys.com/en/articles/how-de-beers-changed-the-diamond-market-with-one-simple-tagline), [Wikipédia, Mary Frances Gerety](https://en.wikipedia.org/wiki/Mary_Frances_Gerety), [WARC](https://www.warc.com/content/article/gale-emmc/de-beers-consolidated-mines-ltd-a-diamond-is-forever-campaign-1947-1990s/en-gb/84137).
- **Plans** : F1620766, F1621163 (plateau de diamants), C041 (plateau tournant), une affiche d'époque du domaine public à trouver.
- **Durée** : 35 s. **Style** : éditorial (Bodoni, compteur d'années 1947 → 1999).

### 2. Pourquoi 6 griffes ?
- **Accroche** : « Ta bague a 6 griffes à cause d'une décision prise en 1886. »
- **Points** :
  1. En 1886, Tiffany présente une bague solitaire à 6 griffes qui lève le diamant au-dessus de l'anneau.
  2. À l'époque, le serti clos (la pierre entourée de métal) était courant.
  3. Lever la pierre laisse entrer plus de lumière.
  4. Selon Tiffany, c'était la première bague à lever le diamant ainsi (affirmation de la marque).
  5. Aujourd'hui, le solitaire à 6 griffes est partout ; 4 griffes montrent plus la pierre, 6 la tiennent par plus de points.
- **Sources** : [Tiffany, presse](https://press.tiffany.com/the-collections/the-tiffany-setting/), [Sotheby's](https://www.sothebys.com/en/articles/the-brilliant-history-of-tiffany-and-co-jewelry).
- **Plans** : N1110865, N1111077 (établi, griffes), C056 (plateau tournant).
- **Durée** : 30 s. **Style** : documentaire (cercle sur les griffes, compteur 4 → 6).
- **À ne pas faire** : montrer une bague Tiffany ou leur logo.

### 3. Regarde le bout de tes griffes
- **Accroche** : « Regarde le bout des griffes de ta bague. Rond ou pointu ? »
- **Points** :
  1. Les griffes rondes : le bout est arrondi, le style classique.
  2. Les griffes en pointe d'aigle : même griffe, mais le bout finit en pointe.
  3. La pointe d'aigle touche moins la pierre et en montre plus le contour.
  4. Elles allongent visuellement une pierre ovale, poire ou marquise.
  5. Question : « Toi, t'es rond ou pointe d'aigle ? » (commentaires).
- **Sources** : [Cullen Jewellery](https://cullenjewellery.com/education/engagement-ring-guidance/choose-engagement-ring-claws), [Ritani](https://ritani.com/blogs/news/claw-prongs-vs-round-prongs). Le point 4 est un avis du métier : à faire confirmer par Rayane avant le montage.
- **Plans** : N1110923, N1110951 (griffes à l'établi), C079 et C082 (marquise à tête florale, vue de près).
- **Durée** : 25 s. **Style** : éditorial, deux pastilles « ROND » / « POINTE D'AIGLE ».

### 4. Ta pierre de naissance date de 1912
- **Accroche** : « Ta pierre de naissance a été choisie par des bijoutiers, en réunion, en 1912. »
- **Points** :
  1. En 1912, l'association nationale des bijoutiers américains (aujourd'hui Jewelers of America) adopte une liste officielle, au Kansas.
  2. La liste est revue en 1952 (alexandrite, citrine, tourmaline, zircon).
  3. La tanzanite s'ajoute à décembre en 2002, le spinelle à août en 2016.
  4. Certains historiens y voient surtout un coup de marketing.
  5. Chez Beto : une pierre de naissance peut être cachée dans l'anneau.
- **Sources** : [National Jeweler](https://nationaljeweler.com/articles/diamonds-gems/supply/4605-rocks-on-how-the-modern-birthstone-list-came-to-be), [Wikipédia, Birthstone](https://en.wikipedia.org/wiki/Birthstone), [International Gem Society](https://www.gemsociety.org/article/history-of-birthstones/).
- **Plans** : C074 à C076 (ovale avec la pierre verte cachée dans l'anneau, seulement une fois que Rayane a confirmé la pierre et l'accord du client), F1620766. **À filmer** : des pierres de couleur seules au plateau tournant.
- **Durée** : 40 s. **Style** : documentaire, compteur d'années 1912 → 2016.

### 5. L'éternité, c'est un serpent
- **Accroche** : « Avant les diamants, l'éternité, c'était un serpent qui se mord la queue. »
- **Points** :
  1. En Égypte ancienne, l'ouroboros (un serpent qui avale sa queue) représente un cycle sans fin.
  2. Une des plus anciennes images connues est sur un coffre doré du tombeau de Toutânkhamon.
  3. On raconte que les Égyptiens croyaient à une « veine de l'amour » allant du 4e doigt au cœur (c'est faux, mais la tradition est restée).
  4. Aujourd'hui, l'éternité se dit avec des pierres tout autour de l'anneau.
  5. Éternité complète (tout le tour) ou semi-éternité (le dessus seulement) : la semi-éternité se met plus facilement à grandeur.
- **Sources** : [GIA, origine de l'alliance](https://4cs.gia.edu/en-us/blog/origin-of-wedding-rings/), [Mental Floss](https://www.mentalfloss.com/history/ouroboros-meaning). Le point 5 (mise à grandeur) est un avis du métier : à faire confirmer par Rayane.
- **Plans** : F1621780 (plateau de bagues), N1086224 (écrin bleu), une image de l'ouroboros du domaine public à trouver (licence notée dans `stock/wm/CREDITS.tsv`).
- **Durée** : 35 s. **Style** : éditorial (Bodoni), cercle animé qui se ferme.

---

## 9 déc. 2026

Recherche faite le 8 déc. 2026. Les pages de gia.edu, 4cs.gia.edu et canada.ca n'ont pas pu être ouvertes depuis la session (accès réseau bloqué) : leurs faits viennent des extraits trouvés par recherche web, pas d'une lecture complète. Plans vérifiés le 8 déc. dans `banque_plans` (exclu = faux) ; aucun code « b16… » n'existe, les plans de fin sont donc les plans de Rayane en consultation (F16…).

### 1. Pourquoi D, et pas A ?
- **Accroche** : « Pour un diamant, la meilleure couleur n'est pas A. C'est D. Pourquoi ? »
- **Angle** : l'échelle de couleur racontée comme une petite enquête : le désordre d'avant, le choix de la lettre D, et ce que veut dire le « E » des pierres de Beto.
- **Points** :
  1. Avant les années 1950, chacun notait la couleur à sa façon : A, AA, AAA, des chiffres, ou des mots comme « blue white ». Source : [GIA, 4Cs Color](https://www.gia.edu/gia-about/4Cs-Color).
  2. Dans les années 1940, Robert M. Shipley, fondateur du GIA, invente l'expression « les 4 C » pour ses élèves. En 1953, le GIA lance l'échelle de couleur de D à Z. Sources : [GIA, A Short History of the 4Cs](https://www.gia.edu/gia-news-research/diamond-quality-short-history-4cs), [GIA, 4Cs Color](https://www.gia.edu/gia-about/4Cs-Color).
  3. Pourquoi D ? Selon le GIA, ses créateurs voulaient repartir à zéro, sans lien avec les anciens systèmes. Ils ont choisi une lettre qu'on n'associait pas à la meilleure qualité. Source : [GIA, 4Cs Color](https://www.gia.edu/gia-about/4Cs-Color).
  4. L'échelle compte 23 lettres en 5 groupes. De D à F : incolore. De G à J : presque incolore. Jusqu'à Z : jaune, brun ou gris pâle. Source : [GIA, 4Cs Color](https://www.gia.edu/gia-about/4Cs-Color).
  5. La pierre est notée à l'envers, sous une lumière contrôlée, à côté de pierres de comparaison. Sources : [GIA, guide de D à Z](https://4cs.gia.edu/en-us/blog/a-guide-to-diamond-color-d-to-z), [IGI, rapports](https://www.igi.org/reports/jewelry-reports/).
  6. Diamants de laboratoire : depuis le 1er octobre 2025, le GIA les décrit avec des mots (« Premium », « Standard ») plutôt qu'avec une lettre. L'IGI garde l'échelle de D à Z. Chez Beto : couleur E, pureté VVS2, certificat IGI dès 1 carat (FAITS.md). Sources : [GIA, communiqué du 26 août 2025](https://www.gia.edu/gia-news-press/updated-laboratory-grown-diamond-services-to-launch-october-1), [IGI, rapports](https://www.igi.org/reports/jewelry-reports/).
- **Plans** : N1085654 (accroche : solitaire dans l’écrin), F1620766 et F1621163 (coffret de diamants, en transition : moins de 2 s), C040 (écrins et pochette du gemmologue, pour le certificat), N1086224 (solitaire rond dans l'écrin).
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague).
- **Durée** : 35 s. **Style** : éditorial (Bodoni) : les lettres A, AA, AAA tombent, puis un grand « D » ; la rangée D → Z défile ; pastille « E · VVS2 · IGI » à la fin.
- **À ne pas faire** : le logo du GIA ou de l'IGI à l'écran ; écrire « E » sur une pierre dont la fiche n'est pas confirmée ; comparer la valeur d'une lettre entre naturel et laboratoire.

### 2. Ta pierre ronde a été calculée en 1919
- **Accroche** : « Ta pierre ronde a été calculée avec des maths, en 1919. Mais peut-être pas par le premier. »
- **Angle** : l'histoire de la taille brillant rond : le livre de Tolkowsky, ses chiffres, et la nuance que peu de gens racontent.
- **Points** :
  1. En 1919, Marcel Tolkowsky, ingénieur belge d'une famille de tailleurs de diamants, publie « Diamond Design » à Londres. Certaines sources parlent d'une thèse, d'autres d'un livre : dire « publie ». Sources : [Wikipédia, Diamond cut](https://en.wikipedia.org/wiki/Diamond_cut), [Brilliance, Marcel Tolkowsky](https://blog.brilliance.com/diamonds/marcel-tolkowsky-brilliant-round-cut-diamond-inventor).
  2. Il calcule les angles qui renvoient le plus de lumière vers l'œil : la brillance (les reflets blancs) et le feu (les éclats de couleur). Source : [Wikipédia, Diamond cut](https://en.wikipedia.org/wiki/Diamond_cut).
  3. Ses chiffres : une table (la grande facette du dessus) de 53 %, une couronne à 34,5°, un pavillon à 40,75°. Sources : [PriceScope, Tolkowsky](https://www.pricescope.com/wiki/diamonds/tolkowsky-ideal-cut-diamond), [GIA, étude sur la brillance du rond](https://www.gia.edu/doc/Modeling-the-Appearance-of-the-Round-Brilliant-Cut-Diamond-An-Analysis-of-Brilliance.pdf).
  4. La taille ronde moderne a 57 ou 58 facettes. La 58e, la colette, est une toute petite facette plate sous la pierre. Source : [GIA, 4Cs Cut](https://www.gia.edu/gia-about/4Cs-Cut).
  5. La nuance : selon Al Gilbertson, chercheur au GIA, des proportions presque pareilles étaient déjà taillées aux États-Unis vers 1903 (« American cut »). Tolkowsky a surtout changé la taille de la table. Sources : [GIA, Geo-Literary Society](https://gia.edu/gia-news-research-geoliterary-society-overlin), [JCK, Roll Over Tolkowsky](https://www.jckonline.com/editorial-article/roll-over-tolkowsky/).
  6. Plus de cent ans plus tard, le rond reste la forme la plus populaire. Source : [IGI, le brillant rond](https://www.igi.org/what-makes-the-round-brilliant-diamond-cut-so-popular/).
- **Plans** : N1085654 (accroche : solitaire dans l'écrin, lumière latérale), N1086224 (solitaire rond, centré), N1080490 (CAD : tête à griffes, zoom), N1079929 (CAD en angle), F1620766 (rangées de pierres, en transition).
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur F1619751.
- **Durée** : 40 s. **Style** : documentaire : « 1919 » en grand ; les chiffres 53 %, 34,5° et 40,75° s'écrivent en texte sur le plan CAD ; compteur de facettes 0 → 58.
- **À ne pas faire** : tracer des angles ou des lignes sur une pierre (ce serait un schéma) ; montrer les pages du livre de 1919 sans vérifier les droits (Tolkowsky est mort en 1991, selon Brilliance) ; dire qu'il a « inventé » la taille ronde.

### 3. Ton or blanc a un secret
- **Accroche** : « Ton or blanc a un secret. Et un jour, il pourrait se voir. »
- **Angle** : or blanc ou platine, expliqué sans faire peur : ce qu'est le rhodium, pourquoi il s'use, et ce qui change avec le platine.
- **Points** :
  1. L'or pur est jaune. L'or blanc, c'est de l'or mélangé avec des métaux blancs, comme le palladium ou le nickel. Sources : [CAMEO, Museum of Fine Arts de Boston, White gold](https://cameo.mfa.org/wiki/White_gold), [Science Notes, White gold](https://sciencenotes.org/what-is-white-gold-composition-and-comparison-to-platinum/).
  2. Ce mélange reste souvent un peu jaune ou gris. On le recouvre donc d'une fine couche de rhodium, un métal très blanc de la famille du platine. Sources : [finishing.com, FAQ rhodium](https://www.finishing.com/faqs/rhodium.shtml), [Blue Nile, guide du rhodium](https://www.bluenile.com/blog/diamonds-jewelry/rhodium-plating-guide).
  3. Le rhodium s'use avec le temps, surtout sous l'anneau, et la teinte de l'or revient. Un bijoutier peut refaire la couche. Sources : [Blue Nile, guide du rhodium](https://www.bluenile.com/blog/diamonds-jewelry/rhodium-plating-guide), [PriceScope, or blanc ou platine](https://pricescope.com/education/white-gold-vs-platinum).
  4. Le platine est blanc-gris de nature : il n'a pas de couche à refaire. Sources : [PriceScope, or blanc ou platine](https://pricescope.com/education/white-gold-vs-platinum), [Blue Nile, platine ou or blanc](https://www.bluenile.com/blog/diamonds-jewelry/platinum-vs-white-gold).
  5. Le platine est plus dense, donc plus lourd au doigt. Avec le temps, il prend une patine satinée, qu'on peut repolir. Sources : [Blue Nile, platine ou or blanc](https://www.bluenile.com/blog/diamonds-jewelry/platinum-vs-white-gold), [PriceScope, or blanc ou platine](https://pricescope.com/education/white-gold-vs-platinum).
  6. Chez Beto : or blanc 14K ou 18K, ou platine (FAITS.md pour le platine, brief §6 pour 14K ou 18K). **À faire confirmer par Rayane** : l'alliage de son or blanc (palladium ou nickel), et si la remise au rhodium fait partie du nettoyage et polissage à vie. Rien de ce point à l'écran avant sa réponse.
- **Plans** : N1108791 (accroche : ponçage, très gros plan sur l'or), N1113049 (polissage au tour), C044 (Benny : anneau en or blanc 14k), C066 (les 4 bagues, dont le jonc large en or blanc 14k), N1104619 (bague retournée sur la cheville : le dessous de l'anneau). **À filmer** : le bain de rhodium à l'atelier, si l'atelier accepte d'être filmé.
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur F1617419.
- **Durée** : 35 s. **Style** : éditorial : deux colonnes « OR BLANC » / « PLATINE » ; le mot « RHODIUM » se pose sur le texte comme une couche, puis s'efface lettre par lettre.
- **À ne pas faire** : montrer une bague de client usée ou jaunie ; dire que l'or blanc est « faux » ou moins bon (les deux sont de vrais métaux précieux).

### 4. Le chiffre caché dans ta bague
- **Accroche** : « 18 carats d'or. 2 carats de diamant. Même mot, rien à voir. »
- **Angle** : 14K ou 18K : ce que dit vraiment le chiffre, et ce que la loi canadienne demande au poinçon.
- **Points** :
  1. En français, « carat » veut dire deux choses : un poids pour les pierres (0,2 g) et la pureté de l'or. L'anglais les sépare : « carat » et « karat ». Les deux viennent du grec « kerátion », la graine de caroube. Sources : [Larousse, carat](https://www.larousse.fr/dictionnaires/francais/carat), [Merriam-Webster, carat ou karat](https://www.merriam-webster.com/grammar/usage-carat-vs-karat), [Wikipédia, Carat (mass)](https://en.wikipedia.org/wiki/Carat_(mass)).
  2. Pour l'or, on compte en 24 parts. 24 carats, c'est de l'or pur. Sources : [Larousse, carat](https://www.larousse.fr/dictionnaires/francais/carat), [OQLF, Grand dictionnaire terminologique](https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/8353783/carat).
  3. 18 carats = 18 parts d'or sur 24, soit 75 %. 14 carats = 14 parts sur 24, environ 58 %. Le reste, ce sont d'autres métaux, qui rendent l'or plus dur et changent sa couleur. Source : [International Gem Society, 14k ou 18k](https://www.gemsociety.org/article/14k-vs-18k-gold-what-is-the-difference).
  4. Le 14K résiste mieux aux rayures. Le 18K a une couleur plus riche. Les deux sont de l'or véritable. Source : [International Gem Society, 14k ou 18k](https://www.gemsociety.org/article/14k-vs-18k-gold-what-is-the-difference).
  5. Au Canada, le poinçon (« 14K », « 18K ») n'est pas obligatoire. Mais s'il y en a un, il doit être exact et accompagné d'une marque de commerce enregistrée ou demandée au Canada. Sources : [Loi sur le poinçonnage des métaux précieux](https://laws-lois.justice.gc.ca/fra/lois/P-19/TexteComplet.html), [Bureau de la concurrence, poinçonnage](https://competition-bureau.canada.ca/en/labelling/precious-metals/precious-metals-marking).
  6. Le Bureau de la concurrence inspecte des bijoux pour vérifier que la qualité annoncée est la vraie (par exemple en 2016). Source : [Bureau de la concurrence, inspections de 2016](https://www.canada.ca/fr/bureau-concurrence/nouvelles/2016/04/le-bureau-de-la-concurrence-mcne-des-inspections-sur-des-bijoux-en-metaux-precieux.html).
  - **À faire confirmer par Rayane** avant d'en parler à l'écran : qu'il travaille en 14K ou 18K (brief §6), que ses bagues sont poinçonnées (brief §5), et que son poinçon est accompagné d'une marque de commerce enregistrée ou demandée, comme le demande la loi.
- **Plans** : N1104119 (accroche : sciage d'un anneau en or jaune), N1106820 (limage, fond pour texte), N1104619 (bague retournée sur la cheville : l'intérieur de l'anneau), F1617830 ou F1618094 (réglette de tailles de diamants, pour le carat des pierres ; vérifier le doigt, jamais l'auriculaire), C056 (Jobby : or jaune 14k). **À filmer** : un très gros plan d'un poinçon à l'intérieur d'un anneau de Beto.
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague).
- **Durée** : 40 s. **Style** : documentaire : « 18/24 = 75 % » et « 14/24 ≈ 58 % » en texte animé (Bodoni) ; pastille « Loi canadienne » sur le plan de l'intérieur de l'anneau.
- **À ne pas faire** : une barre ou un graphique de 24 parts (ce serait un schéma) ; montrer un poinçon d'une autre marque.

### 5. La bague de Napoléon avait deux pierres
- **Accroche** : « La bague de fiançailles de Napoléon avait deux pierres. Et un nom en français. »
- **Angle** : la bague « toi et moi », de Joséphine à aujourd'hui : une pierre pour chacun.
- **Points** :
  1. « Toi et moi » : deux pierres côte à côte sur le même anneau, une pour chacun des deux amoureux. Sources : [Sotheby's, Toi et Moi](https://www.sothebys.com/en/articles/two-stones-symbolizing-love-since-1796-the-toi-et-moi-ring), [CaratLane, Toi et Moi](https://www.caratlane.com/blog/toi-et-moi-ring-meaning-history-styles/).
  2. En 1796, Napoléon Bonaparte offre à Joséphine une bague toi et moi : un saphir bleu et un diamant, tous deux en forme de poire, face à face. Sources : [Fondation Napoléon, revue de presse (Time)](https://www.napoleon.org/en/magazine/press-review/time-online-napoleon-and-josephines-engagement-ring-sold-at-auction-for-949000), [JCK](https://www.jckonline.com/editorial-article/napoleons-engagement-ring-sells-for-more-than-1-million/).
  3. Le 24 mars 2013, la maison Osenat la met aux enchères à Fontainebleau, près de Paris. Sources : [The World](https://theworld.org/stories/2016/07/30/napoleon-and-josephine-engagement-ring-sells-auction-949000), [JCK](https://www.jckonline.com/editorial-article/napoleons-engagement-ring-sells-for-more-than-1-million/).
  4. Elle part à environ 949 000 $ US, sans les frais, bien au-delà de son estimation. Sources : [Fondation Napoléon, revue de presse (Time)](https://www.napoleon.org/en/magazine/press-review/time-online-napoleon-and-josephines-engagement-ring-sold-at-auction-for-949000), [The World](https://theworld.org/stories/2016/07/30/napoleon-and-josephine-engagement-ring-sells-auction-949000).
  5. En 1953, John F. Kennedy offre à Jacqueline Bouvier une toi et moi : un diamant et une émeraude. Source : [Sotheby's, Toi et Moi](https://www.sothebys.com/en/articles/two-stones-symbolizing-love-since-1796-the-toi-et-moi-ring).
  6. Le style revient chez les joailliers d'aujourd'hui, souvent avec deux formes ou deux couleurs. Chez Beto, les diamants de laboratoire existent en rose, jaune, bleu, champagne et vert (FAITS.md). Source : [The Jewellery Editor, Toi et Moi](https://www.thejewelleryeditor.com/jewellery/article/true-romance-toi-et-moi-rings). **À faire confirmer par Rayane** avant le montage : qu'il fait des toi et moi sur mesure, et quelle pièce montrer.
- **Plans** : F1625121 (accroche : deux petites boîtes de pierres sur tapis noir), F1620766 (coffret de diamants, en transition), F1632578 (Rayane tient la main d'une cliente qui porte une bague ovale ; vérifier le doigt), portraits peints de Napoléon et de Joséphine du domaine public (licence notée dans `stock/wm/CREDITS.tsv`). **À filmer** : deux pierres de couleur côte à côte au plateau tournant.
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague).
- **Durée** : 40 s. **Style** : documentaire : portraits d'époque avec un lent zoom ; dates 1796 → 1953 → 2013 en Bodoni ; les mots « TOI » et « MOI » glissent l'un vers l'autre.
- **À ne pas faire** : la photo de la vraie bague de Joséphine ou de celle de Jackie Kennedy (photos de maisons de vente et d'agences, protégées) ; appeler « saphirs » les pierres bleues de F1625121 ; dire que Napoléon a inventé ce style (la monture de 2013 était décrite comme du XVIIIe siècle).

## 10 déc. 2026

Recherche faite le 9 déc. 2026 (recherche web ; les pages n'ont pas été lues en entier, les faits viennent des extraits). Plans vérifiés le 9 déc. dans `banque_plans` (exclu = faux, hors séance de consultation sauf la fin). Rappel : aucun numéro de certificat lisible à l'écran.

### 1. La première bague en diamant avait une lettre
- **Accroche** : « La première bague de fiançailles en diamant connue date de 1477. Et elle formait une lettre. »
- **Angle** : d'où vient la bague en diamant : Maximilien et Marie de Bourgogne, ce qui est sûr et ce qui est raconté.
- **Points** :
  1. En 1477, l'archiduc Maximilien d'Autriche se fiance à Marie de Bourgogne et lui offre une bague sertie de diamants. C'est la plus ancienne bague de fiançailles en diamant dont on a une trace écrite. Sources : [GIA, Engagement Rings Through the Ages](https://www.gia.edu/gia-news-research-engagement-rings-through-ages), [Sotheby's, E is for Engagement Ring](https://www.sothebys.com/en/articles/the-a-z-of-jewelry-e-is-for-engagement-ring).
  2. Selon le GIA, un conseiller lui écrit de faire faire une bague avec un diamant pour les fiançailles. Sources : [GIA, Engagement Rings Through the Ages](https://www.gia.edu/gia-news-research-engagement-rings-through-ages), [National Geographic](https://www.nationalgeographic.com/premium/article/diamond-engagement-rings-history-debeers-marketing).
  3. On raconte que les diamants dessinaient un « M », pour Marie. Le dessin exact de la bague n'est pas prouvé : le dire comme une histoire. Source : [Skyjems, Archduke Maximilian 1477](https://skyjems.ca/pages/encyclopedia-diamond-engagement-archduke-maximilian-1477).
  4. Les fiançailles servaient aussi une alliance entre la Bourgogne et les Habsbourg : la bague était un geste d'amour et de pouvoir. Source : [Skyjems, Archduke Maximilian 1477](https://skyjems.ca/pages/encyclopedia-diamond-engagement-archduke-maximilian-1477).
  5. Selon Sotheby's, c'est le point de départ de la tradition de la bague de fiançailles en diamant. Source : [Sotheby's, E is for Engagement Ring](https://www.sothebys.com/en/articles/the-a-z-of-jewelry-e-is-for-engagement-ring).
  6. Plus de 500 ans plus tard, chaque bague de Beto est dessinée pour une seule personne (FAITS.md).
- **Plans** : N1110865 (accroche : ajustement d'une monture à griffes à l'établi), N1104119 (sciage d'un anneau en or jaune à l'établi), C064 (les 4 bagues ensemble), N1085654 (solitaire dans l'écrin).
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague).
- **Durée** : 35 s. **Style** : documentaire : « 1477 » en Bodoni géant ; un « M » se forme lettre à lettre en texte (jamais dessiné en diamants : ce serait une maquette).
- **À ne pas faire** : dire que Maximilien a « inventé » la bague de fiançailles ; montrer le portrait de Niklas Reiser comme une preuve (il est souvent mal interprété, selon Skyjems) ; dessiner la bague.

### 2. La veine de l'amour n'existe pas
- **Accroche** : « On t'a dit qu'une veine relie l'annulaire au cœur ? Elle n'existe pas. »
- **Angle** : pourquoi l'annulaire gauche : le mythe de la « vena amoris », d'où il vient vraiment, et pourquoi on garde la tradition.
- **Points** :
  1. On raconte qu'une veine, la « vena amoris » (veine de l'amour), irait directement de l'annulaire gauche au cœur. Source : [Wikipédia, Vena amoris](https://en.wikipedia.org/wiki/Vena_amoris).
  2. Beaucoup de sites l'attribuent aux Égyptiens ou aux Romains, sans source solide. L'expression apparaît par écrit dans un traité anglais sur le mariage d'Henry Swinburne, en 1686. Source : [Wikipédia, Vena amoris](https://en.wikipedia.org/wiki/Vena_amoris).
  3. En anatomie, aucun doigt n'a de veine spéciale vers le cœur : leurs veines se ressemblent toutes. Source : [Wikipédia, Vena amoris](https://en.wikipedia.org/wiki/Vena_amoris).
  4. La tradition de l'annulaire gauche est restée, surtout par habitude. Dans certains pays, on porte la bague à la main droite. Sources : [The Knot, quelle main ?](https://www.theknot.com/content/ring-finger-what-hand-wedding-engagement-ring), [GIA, Origin of Wedding Rings](https://4cs.gia.edu/blog/origin-of-wedding-rings/).
  5. La vraie question à se poser : la grandeur. Chez Beto, la mise à grandeur est offerte une fois après la réception (brief §5 : ponctuelle, jamais « à vie »).
- **Plans** : C041 (marquise de Benny, tour complet au plateau tournant), C066 (les 4 bagues), N1086069 (écrin). **À filmer** : une bague passée à l'annulaire gauche d'une vraie main (accord écrit), jamais l'auriculaire ; c'est aussi le plan 0c de `LISTE_A_FILMER.md`.
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague).
- **Durée** : 30 s. **Style** : éditorial : le mot « MYTHE » tamponné sur « vena amoris », puis la date 1686 en grand.
- **À ne pas faire** : un schéma de main ou de veines (maquette interdite) ; un plan de la séance de consultation avant la fin ; dire « les Romains croyaient… » comme un fait.

### 3. La marquise a la forme d'une bouche ?
- **Accroche** : « On raconte que cette forme de diamant copie la bouche d'une marquise. »
- **Angle** : la taille marquise : la légende de Louis XV et de Madame de Pompadour, et ce que l'histoire peut vraiment prouver.
- **Points** :
  1. On raconte que Louis XV a demandé un diamant taillé comme les lèvres de Madame de Pompadour, sa favorite. Sources : [Lang Antiques, Marquise Cut](https://langantiques.com/university/Marquise_Cut), [International Gem Society, histoire de la marquise](https://www.gemsociety.org/article/history-marquise-diamonds/).
  2. Elle devient marquise de Pompadour en 1745 : la taille porterait son titre. Source : [International Gem Society, histoire de la marquise](https://www.gemsociety.org/article/history-marquise-diamonds/).
  3. Les archives de l'époque ne confirment pas cette commande, et des pierres en ovale pointu existaient déjà au XVIIe siècle. Source : [Skyjems, Marquise Cut](https://skyjems.ca/pages/encyclopedia-marquise-cut).
  4. Son autre nom, « navette », veut dire petit bateau, pour sa forme de coque. Sources : [Skyjems, Navette](https://skyjems.ca/pages/encyclopedia-navette), [Sotheby's, guide de la marquise](https://www.sothebys.com/en/articles/a-luxury-buyers-guide-to-marquise-diamonds).
  5. Sa forme allongée fait paraître la pierre plus grande pour son poids et allonge le doigt. Source : [Sotheby's, guide de la marquise](https://www.sothebys.com/en/articles/a-luxury-buyers-guide-to-marquise-diamonds). Les pointes sont fragiles : on les protège par des griffes (LISTE_A_FILMER.md, script 1, à faire dire par Rayane).
- **Plans** : C042 (marquise de Benny, 2 ct, diamant de laboratoire E VVS2, or blanc 14k, de face), C044 (son anneau), N1110865 (griffes à l'établi). Pas de C074 à C084 tant que Rayane n'a pas confirmé leurs faits.
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague).
- **Durée** : 35 s. **Style** : documentaire : « 1745 » et « Versailles » en Bodoni ; le mot « LÉGENDE ? » reste en coin de l'écran pendant toute l'histoire.
- **À ne pas faire** : un portrait de Pompadour sans vérifier qu'il est du domaine public (licence dans `stock/wm/CREDITS.tsv`) ; dire la légende comme un fait.

### 4. Ton diamant porte un numéro secret
- **Accroche** : « Ton diamant de laboratoire a un numéro gravé dessus. Tu ne peux pas le voir à l'œil. »
- **Angle** : l'inscription au laser sur le rondiste : ce qu'elle dit, comment la vérifier, et pourquoi le certificat compte plus que la gravure.
- **Points** :
  1. Beaucoup de diamants certifiés portent une inscription au laser sur le rondiste (le contour de la pierre), visible seulement à la loupe. Sources : [GIA, FAQ inscription au laser](https://www.gia.edu/gia-faq-analysis-grading-laser-inscription), [Whiteflash, Laser Inscription](https://www.whiteflash.com/diamond-education/diamond-laser-inscription/).
  2. Sur un diamant de laboratoire certifié par l'IGI, l'inscription commence par « LG », puis le numéro du rapport. Sources : [Whiteflash, Laser Inscription](https://www.whiteflash.com/diamond-education/diamond-laser-inscription/), [IGI, exemple de rapport](https://pdf.igi.org/ID727545212.pdf).
  3. Le rapport IGI dit aussi comment la pierre a été créée (par exemple, par croissance CVD). Source : [IGI, exemple de rapport](https://pdf.igi.org/ID727545212.pdf).
  4. Une inscription seule n'est pas une garantie : le GIA a signalé de fausses inscriptions. On compare la pierre et son rapport, et on vérifie le numéro auprès du laboratoire. Sources : [GIA, fausses inscriptions](https://www.gia.edu/gia-news-press/gia-lab-prevents-attempted-fraud), [Whiteflash, Laser Inscription](https://www.whiteflash.com/diamond-education/diamond-laser-inscription/).
  5. Chez Beto : certificat IGI pour toute pierre de 1 carat et plus (FAITS.md).
- **Plans** : C040 (écrins et pochette du gemmologue ; l'écran montre le prénom d'un client : jamais en gros plan), N1086224 (solitaire rond dans l'écrin), F1625121 (deux coffrets de diamants). **À filmer** : la pierre à la loupe ou au microscope, l'inscription floue ou hors foyer (jamais un numéro lisible).
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague).
- **Durée** : 30 s. **Style** : éditorial : « LG ••••••••• » en texte, les chiffres masqués ; zoom lent vers le contour de la pierre.
- **À ne pas faire** : montrer un vrai numéro de rapport ou un certificat de client ; le logo de l'IGI ou du GIA ; dire qu'une pierre sans inscription est fausse.

### 5. Un diamant en quelques semaines
- **Accroche** : « Ce diamant a poussé dans une machine. Et c'est quand même un vrai diamant. »
- **Angle** : comment naît un diamant de laboratoire : les deux méthodes (HPHT et CVD), en mots simples, sans opposer au naturel.
- **Points** :
  1. Un diamant de laboratoire est du carbone pur, de dureté 10, avec essentiellement les mêmes propriétés que le naturel (FAITS.md).
  2. Première méthode, la HPHT (haute pression, haute température) : on recrée les conditions où se forme un diamant naturel. Selon le GIA, la croissance prend d'une heure à quelques semaines, selon la taille et la qualité voulues. Source : [GIA, HPHT and CVD](https://www.gia.edu/hpht-and-cvd-diamond-growth-processes).
  3. Deuxième méthode, la CVD (dépôt chimique en phase vapeur) : de petites plaques de diamant, les germes, sont placées dans une chambre remplie d'un gaz qui contient du carbone, chauffée vers 900 à 1 200 °C. Le diamant grandit couche par couche. Source : [GIA, HPHT and CVD](https://www.gia.edu/hpht-and-cvd-diamond-growth-processes).
  4. Selon le GIA, la plupart des diamants de laboratoire qu'il voit aujourd'hui viennent de la CVD. Source : [GIA, mise à jour de l'été 2024](https://www.gia.edu/gia-news-research/summer-2024-gia-update-on-laboratory-grown-diamonds).
  5. Les laboratoires reconnaissent la méthode de croissance, et le rapport IGI l'indique. Sources : [GIA, identifier un diamant de laboratoire](https://gia.edu/identifying-lab-grown-diamonds), [IGI, exemple de rapport](https://pdf.igi.org/ID727545212.pdf).
  6. Chez Beto : diamants de laboratoire couleur E, pureté VVS2, certificat IGI dès 1 carat (FAITS.md).
- **Plans** : F1626012 (accroche : la pierre dans la pince, 3,5 premières secondes seulement), N1086069 (écrin), N1080839 (CAD, 8,8 s), C064 (les 4 bagues), N1113049 (polissage).
- **Fin** : « Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane », sur la fin standard (F1620314 au ralenti, 1,1 premières secondes seulement ; F1632098, Rayane prend une bague pavée ; puis une bague).
- **Durée** : 40 s. **Style** : éditorial : deux colonnes « HPHT » et « CVD » en texte ; « 900 à 1 200 °C » qui monte comme un compteur.
- **À ne pas faire** : dessiner un réacteur, une pierre ou des couches (schéma interdit) ; une image d'usine qui n'est pas à nous ; dire « meilleur » ou « moins bon » que le naturel ; donner un nombre de semaines pour la CVD (pas de source).

## 10 déc. 2026 (suite : 10 idées par jour)

Rayane, 10 déc. 2026 : « J'aimerais 10 idées et vidéos par jour, tester et grow le plus possible ». Les idées 1 à 5 sont plus haut. Les plans des gants noirs (N1087307, N1087984, N1089094) ont été retirés des idées : ils sont dans `footage_rules.BANNED`.

### 6. La bague la plus célèbre du monde était dans un catalogue (Estelle, moyen, adaptation)
- **D'après** : TikTok ES, 2,7 M vues, 10 k partages (la bague de Lady Di refaite).
- **Accroche** : « La bague de fiançailles la plus célèbre du monde ? Elle était dans un catalogue. »
- **Points** : en 1981, Lady Diana choisit une bague : un saphir ovale entouré de diamants, en or blanc 18 carats (selon le joaillier qui l'a faite) ; le saphir viendrait du Sri Lanka (BBC, 2011) ; on raconte qu'elle était offerte à tous, en catalogue, et que ça a surpris à la cour ; aujourd'hui, c'est la bague de Kate Middleton (BBC, 2011). Fin : « Ta bague, elle, ne sera dans aucun catalogue. »
- **Sources** : [BBC, Royal ring sapphire « came from Sri Lanka »](https://www.bbc.com/news/world-south-asia-13214228) ; [People, Princess Diana's engagement ring](https://people.com/all-about-princess-diana-engagement-ring-11782086). **Avant de monter** : trouver une source solide pour « catalogue » (sinon le dire « on raconte que »), et ne jamais nommer le joaillier à l'écran.
- **Plans** : C072 (bague rose, de face), N1085654 (écrin), F1625121 (coffrets de diamants). Aucune photo de la princesse ni de sa bague.
- **Durée** : 40 s. **Style** : documentaire, « 1981 » en Bodoni géant.

### 7. Nettoie ta bague comme un bijoutier (Estelle, court)
- **Accroche** : « Ta bague brille moins ? Ce n'est pas la pierre. C'est ta crème à mains. »
- **Points** : selon le GIA, faire tremper dans de l'eau tiède avec un peu de savon doux, brosser avec une brosse à dents souple et propre, rincer, sécher avec un linge doux qui ne peluche pas ; une brosse trop dure ou un produit fort peut abîmer une monture fragile ; chez Beto, nettoyage et polissage à vie (FAITS.md). Partage : « Envoie ça à quelqu'un qui n'a jamais nettoyé sa bague. »
- **Source** : [GIA, Secrets to Keeping Your Diamond Sparkling](https://www.gia.edu/gia-news-research-secrets-keep-diamond-sparkling).
- **Plans** : N1113049 (polissage à l'atelier), F1656960 (solitaire rond qui brille), N1086224. **À filmer** : la bague dans un bol d'eau, brosse à dents (plan facile chez soi).
- **Durée** : 25 s. **Style** : liste en 3 étapes, gros chiffres.

### 8. Commandez avant le 11 décembre (reel sans voix, texte approuvé)
- **D'après** : TikTok EN, 13,5 M vues (« il la faut dans deux semaines »).
- **Texte** : la pub de Noël approuvée, mot pour mot (brief §6). Jamais une date de livraison.
- **Monté** : `reels_adapt.py` `A05_sapin`.

### 9. 14 carats ou 18 carats, en une phrase (Estelle, court)
- **Accroche** : « 14 carats, 18 carats… Le chiffre te dit combien d'or il y a vraiment. »
- **Points** : l'or pur, c'est 24 carats ; 14 carats = 14 parts d'or sur 24, environ 58 % ; 18 carats = 18 sur 24, 75 % ; le reste est un alliage qui rend l'or plus dur et lui donne sa couleur (jaune, blanc ou rose) ; Rayane travaille en 14 k et 18 k (FAITS.md, brief §6). Aucune opinion sur « le meilleur ».
- **Source** : [Wikipédia, Carat (pureté)](https://fr.wikipedia.org/wiki/Carat_(pureté)).
- **Plans** : N1104119 (sciage d'un anneau en or jaune), N1080839 (CAD), C072. **Style** : « 14/24 » et « 18/24 » en Bodoni, qui se remplissent comme une jauge en texte (pas de schéma).
- **Durée** : 25 s.

### 10. Pourquoi le platine prend une semaine de plus (Estelle, court)
- **Accroche** : « Une bague en platine prend une semaine de plus. La raison : 1 768 degrés. »
- **Points** : le platine fond vers 1 768 °C, l'or pur vers 1 064 °C ; il faut donc plus de chaleur et un travail différent à la fonte ; chez Beto : environ 2 semaines en or, 3 en platine, après l'approbation du design (FAITS.md). Jamais une date de livraison.
- **Sources** : [Wikipédia, Platine](https://fr.wikipedia.org/wiki/Platine) ; [Wikipédia, Or](https://fr.wikipedia.org/wiki/Or).
- **Plans** : N1104119 (atelier), N1113049 (polissage), N1086069 (écrin). **À filmer** : une fonte (sans client reconnaissable ; pas une vidéo de suivi client).
- **Durée** : 25 s. **Style** : compteur « 1 064 °C » qui monte à « 1 768 °C ».

## 11 déc. 2026 (10 essais du jour)

Bilan des plans : F1622602, F1623343, F1624169 (bague d'essai à l'auriculaire de la cliente), F1625425 (bague au bout du gant) et F1631410 (pierres posées sur les doigts) sont bannis (`footage_rules.BANNED`) ; F1617419 seulement jusqu'à 1,4 s. Quatre nouvelles pistes Mixkit (225, 228, 485, 783) pour ne plus répéter les mêmes quatre musiques.

### 1. « Les diamants de labo, c'est du faux » (reel sans voix, monté : `reels_wave21.py` `W21_mythe_labo`)
- Format gagnant du mythe démonté (W06 : 165 vues, 55,4 % de saut). Faits : FAITS.md, Science (GIA). Fin sans jugement naturel contre laboratoire.

### 2. Ce qui vient avec ta bague (reel sans voix, monté : `W21_inclus`)
- Liste de 4 inclusions (FAITS.md) + « enregistre-la pour comparer » : vise les enregistrements.

### 3. Nos clients, sur Google (reel sans voix, monté : `W21_avis`)
- Rayane en première image, 4 avis mot pour mot (FAITS.md). Format de T01, le seul à avoir passé la barre des 72 h en novembre.

### 4. La veine de l'amour (reel sans voix, monté : `W21_veine`)
- Légende démontée (FAITS.md) + « envoie ça à quelqu'un qui y croyait » : vise les envois. Aucune bague sur un doigt.

### 5. Variante de l'indice, vue de celle qui reçoit (déjà monté : `A06_indice_recu`, 11 déc. à 15 h)

### 6. Adaptation « Le test ultime » (EN, 2,8 M vues, 49 k partages)
- **Avant de monter** : lire la transcription (Influencers.club, 20 crédits) et noter l'accroche mot pour mot dans `BANQUE_FORMATS.md` §4. Si c'est un test de pierre (buée, loupe), le refaire seulement avec un fait sourcé (GIA) et nos plans.

### 7. Nettoie ta bague comme un bijoutier (Estelle, court ; monté : `explainers/nettoyage.py`)

### 8. 14 carats ou 18 carats (Estelle, court ; monté : `explainers/or_carats.py`)

### 9. 1 768 degrés : le platine (Estelle, court ; monté : `explainers/platine.py`)
- On ne dit pas que la température explique le délai : les faits côte à côte (fonte, densité, 2 semaines en or, 3 en platine, 24 janvier pour la Saint-Valentin).

### 10. Noël est passé ? La Saint-Valentin, non (reel sans voix, monté : `W21_valentin`, 12 déc. à 17 h 10)
- **Accroche** : « Trop tard pour Noël ? » puis « Pas pour la Saint-Valentin. »
- **Fait** : commander avant le 31 janvier (or) ou le 24 janvier (platine) (FAITS.md, brief §6). Jamais une date de livraison, jamais « garanti ».
- **Plans** : peu utilisés (`banque_plans`, `deja_publie` le plus bas) : N1110865, N1107433, N1085654.

## 11 déc. 2026 (suite : règle « 5 concepts par jour, en français puis en anglais »)

Chaque concept a un bloc `EN` dans son script (`explainer.py --lang en`, voix Jane) ; la version anglaise sort le lendemain.

### 11. Simple ou travaillée ? (débat, Estelle ; monté : `explainers/debat_simple.py`, 12 déc. 18 h 15)
- Question fermée « 1 ou 2 ? ». Révélation : le « solitaire tout simple » cache un halo et une petite pierre verte. 9 sur 10 modifient ou dessinent leur bague (The Knot 2026).

### 12. 61 % de labo aux États-Unis (actualité ; monté : `explainers/labo_61.py`, 12 déc. 22 h 15)
- The Knot 2026, jamais « au Canada » (aucun chiffre officiel). Fin : « labo ou naturel ? c'est toi qui choisis ».

### 13. L'or jaune est revenu (actualité ; monté : `explainers/or_jaune.py`, 13 déc. 17 h 10)
- 39 %, hausse de 140 % en cinq ans (The Knot 2026). « Team jaune ou team blanc ? »

### 14. 3 règles avant d'acheter sa bague en cachette (adaptation ES 712 k ; monté : `explainers/en_cachette.py`, 13 déc. 18 h 15)
- Même sujet que A02 (texte seul, 10 déc.) : test texte contre voix.

### 15. Rond ou ovale ? (comparatif ; monté : `explainers/rond_ovale.py`, 13 déc. 22 h 15)
- Rond 26 %, ovale 25 % (The Knot 2026).

### 16. 10 bagues, 2 bijouteries (actualité ; monté : `explainers/dix_bagues.py`, 14 déc. 17 h 10)
- La moyenne avant de choisir, aux États-Unis (The Knot 2026) ; 64 % achètent en magasin. Chez Beto : pas de vitrine, ta bague dessinée en 3D.

### 17. Team blanc ou team couleur ? (débat ; monté : `explainers/blanc_couleur.py`, 14 déc. 18 h 15)
- 83 % de diamants blancs (The Knot 2026) ; couleurs offertes en labo : rose, jaune, bleu, vert, champagne. Montré sur la bague rose (3 ct, or jaune 14k).

### 18. La bague de Diana venait d'un catalogue (adaptation ES 2,7 M ; monté : `explainers/diana.py`, 14 déc. 22 h 15)
- 1981, catalogue d'un joaillier de Londres (jamais nommé), saphir ovale de 12 ct et 14 diamants ; 2010, Kate. Sources : The Knot, Hello! (2022), Town & Country. Pendant sa description : plans neutres, jamais une bague de Beto présentée comme la sienne.

### Idées pour les jours suivants (à vérifier avant de monter)
- « Labo ou moissanite ? » : la moissanite et le saphir sont les pierres de centre autres que le diamant les plus choisies (The Knot 2026). Expliquer la différence (sources GIA), sans jugement.
- « L'inscription au laser » : les diamants de laboratoire certifiés portent une inscription sur leur rondiste (à sourcer : IGI, GIA).
- « Solitaire : 38 % » : pourquoi le solitaire reste le premier style (The Knot 2026), puis « simple ne veut pas dire ordinaire ».
- « Combien de temps pour faire une bague ? » : 48 h pour le 3D, environ 2 semaines de fabrication (3 en platine), l'atelier étape par étape.
- « Hot take » d'une conseillère en bagues (vidéo EN de 760 k vues, transcription à lire avant d'adapter).
