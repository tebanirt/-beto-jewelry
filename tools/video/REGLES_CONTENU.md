# Règles du contenu Instagram — Beto Jewelry

Version 1 du 27 nov. 2026, écrite à la demande de Rayane : « fais une étude complète de pourquoi on ne dépasse jamais les 200 vues… fais-toi des règles claires… sois toujours très strict sur la qualité… amélioration constante automatique ».

Ce fichier passe avant tout autre réglage de la production quotidienne. `DONNEES.md` garde l'historique et les chiffres. Ici, il n'y a que les règles en vigueur.

## 00. Règle du 13 déc. 2026 : reels d'essai seulement, 1 à 2 par jour, une variable par semaine (passe avant tout le reste de ce fichier)

Rayane, 13 déc. 2026 : « On garde tout sur TryReels jusqu'à qu'on ait des vidéos qui blow up vraiment. Exemple, 600 vues ou plus. Et que tu vérifies que c'est une vidéo assez qualitative et professionnelle qui va bien passer sur mon compte. » Il a aussi dit « Oui » à la ligne 4 du plan de l'étude du 13 déc. (nouveau rythme).

- **Reels d'essai seulement, passage manuel.** `meta_direct.py prepare` utilise `MANUAL` par défaut ; avec Supermetrics, `trial_reel: {graduation_strategy: "MANUAL"}`. Jamais `SS_PERFORMANCE`. Jamais `--normal`, jamais de publication épinglée.
- **2 concepts par jour, chacun en français et en anglais : 4 reels par jour** (Rayane, 13 déc. 2026, en précisant la ligne 4 : « on passe à 2 vidéos… beaucoup plus qualitatifs… mais en vrai ça fait 4 quand même, parce qu'on va faire 2 en français, 2 en anglais »). Les 5 concepts par jour du 11 déc. s'arrêtent.
  - Heures (Toronto) : français à 19 h 30 et 21 h ; anglais (les concepts de la veille) à 17 h 10 et 22 h 15.
  - Le jumeau anglais garde les règles du 13 déc. plus bas (autre première image, autre musique, le lendemain).
  - **Les reels déjà programmés restent tels quels** (Rayane : « tous ceux qui ont déjà été faits et programmés et travaillés dessus, on les garde »), en reels d'essai. La file court jusqu'au 16 déc. : les nouveaux reels remplissent les jours à partir du 17 déc., et jamais plus de 4 par jour au total. D'ici là, la production quotidienne prépare les prochains concepts avec plus de soin.
- **Une seule variable par semaine.** Le lundi, choisir une variable (voix de Rayane, voix de synthèse ou sans voix ; type d'accroche ; durée ; première image ; sujet) et la noter dans DONNEES.md. Tout le reste reste pareil pendant la semaine. Le dimanche : conclusion chiffrée (vues médianes, saut, partages, abonnements), puis la variable suivante.
- **Au moins 8 oui sur 10, sans échec aux questions 1, 2 et 4** (grille du §2, refaite le 27 déc. 2026, jugée par un agent neuf). Sinon, le reel ne sort pas.
- **Ce qui est prêt n'est pas perdu** : les reels montés et conformes attendent en réserve (`social_reels.status = 'rendered'`) et sortent au rythme de 2 par jour, les meilleurs d'abord.
- **Voix** : la vraie voix de Rayane (messages vocaux de 30 s, plan du 13 déc., ligne 3) remplace Estelle dès qu'elle est disponible.
- **Contrôle de qualité avant le vrai fil** (en plus des 600 vues). Un reel d'essai passe seulement si tout est vrai :
  1. accroche lisible dès la première image, sans faute ;
  2. bague nette, bien éclairée, centrée, aucun titre dessus ; aucun plan interdit (footage_rules.py) ;
  3. chaque texte reste le temps d'être lu (pacing.py) ; sous-titres lisibles sur téléphone ;
  4. son propre : musique libre de droits, aucune coupure, voix naturelle (une voix de synthèse qui sonne robotique ne passe pas) ;
  5. tous les faits sont sourcés ; aucun prix, délai ou promesse hors du brief ;
  6. taux de saut sous 75 % et temps moyen regardé d'au moins 40 % de la durée ;
  7. le reel ressemble à la marque (luxe moderne, épuré) : Rayane serait fier de le voir en haut de son profil.
  Le verdict, point par point, va dans le courriel des 600 vues (brief §10). Un reel qui échoue au contrôle reste en reel d'essai, même au-delà de 600 vues, et donne une nouvelle version corrigée.

## 0. Règle de Rayane du 10 déc. 2026 : publier beaucoup, varié, et s'améliorer chaque jour (passe avant les §2 et §3)

Ses mots : « je te donne le go pour faire des vidéos comme Estelle, comme les deux qu'on a fait sur la cathédrale… on arrête avec on va pas poster ci, ça. Je te donne le go pour poster n'importe quoi tant que ça va pas affecter mon business négativement… à chaque jour tu prends un compte rendu… tu essaies toujours 5 nouvelles choses… je te donne l'ordre de toujours t'auto-améliorer ».

- **Règle de Rayane du 11 déc. 2026 : 100 % automatique, 5 vidéos par jour, chacune en français et en anglais (passe avant les points ci-dessous)**. Ses mots : « Je veux tout automatiser à 100 %… Je ne veux pas accepter chaque vidéo… Bien sûr, je joue dans les trials… à chaque fois que tu postes une vidéo en français, tu postes la même vidéo en anglais… une voix en anglais… qui a l'air quand même humain, avec un peu le même ton… poster 5 vidéos par jour. Toujours originales… éducatif… controverse… les news avec le lab et le naturel… à chaque jour… compte rendu… pas redondant… ce qui n'a pas marché après 1, 2, 3 fois, tu l'enlèves et peut-être on le réessayera dans quelques mois ».
  - **Tout est publié par l'agent**, sans accord vidéo par vidéo, et seulement en reels d'essai.
  - **5 concepts par jour, chacun en 2 langues (10 reels)**. La version anglaise garde le même montage, sauf la première image et la musique (changement du 13 déc. plus bas) ; la voix, les sous-titres et les textes à l'écran changent aussi. Elle se fait avec le bloc `EN` du script et `explainer.py --lang en`, voix « Jane » de Pocket TTS : la voix anglaise du catalogue la plus proche d'Estelle (environ 207 Hz contre 229 Hz), accent nord-américain. Le clonage de la voix d'Estelle en anglais demande des poids protégés (connexion Hugging Face) : pas disponible.
  - **La version anglaise sort le lendemain de la française**, à une autre heure, pour ne jamais avoir la même première image le même jour. Hypothèse à mesurer : Instagram ne la traite pas comme du contenu recyclé. Le compte rendu compare les deux.
  - **Changement du dimanche 13 déc. 2026 : le jumeau anglais ouvre sur un autre plan et avec une autre musique.** L'hypothèse ci-dessus est fausse.
    - Preuve : les deux premiers jumeaux au même montage ont eu 0 vue (couleur D) et 22 vues (cathédrale, 89,5 % de saut), contre 108 et 113 vues pour les originaux français.
    - Pourquoi : Instagram remplace un reel presque identique par l'original dans les recommandations (Engadget, 2024 ; PetaPixel, 30 avr. 2026).
    - Comment : dans le bloc `EN`, `first_shots` (autres plans pour la 1re ligne) et `music` (autre piste). La voix, les textes et la langue changent déjà ; le reste du montage reste le même.
    - À revoir après 10 jumeaux mesurés à 72 h : si leur médiane reste sous 50 vues, on change aussi l'ordre des plans, ou on met l'anglais en pause 3 mois.
  - **Le mélange de chaque jour** :
    - au moins 1 actualité : marché du labo et du naturel, tendances, chiffres d'une étude datée. Toujours sourcée, avec « aux États-Unis » quand le chiffre est américain ;
    - au moins 1 débat qui fait commenter, avec une question fermée (« 1 ou 2 ? », « team jaune ou team blanc ? ») ;
    - au moins 1 vidéo éducative ;
    - au moins 1 adaptation (§0bis).
  - **Jamais deux jours de suite le même sujet**, ni la même ouverture.
  - **Une controverse vise une idée**, jamais une personne, une marque ou le choix d'un client. Jamais « nul » sur une bague de Beto, jamais de jugement entre naturel et laboratoire. Une opinion forte se dit « certains disent… ».
  - **Le compte rendu quotidien regarde sous plusieurs angles** : sujet, format, durée, accroche, langue (français contre anglais), voix (Estelle, Jane, sans voix), heure et première image. Il donne aussi 5 améliorations ou idées nouvelles.
  - **Retrait après 1 à 3 essais**. Un format ou un sujet est retiré après un seul essai s'il a moins de 100 vues et plus de 80 % de saut à 72 h, sinon après 3 essais de suite sous 300 vues. Il est noté « en pause jusqu'au <date + 3 mois> » dans `BANQUE_FORMATS.md`, puis réessayé autrement.
  - **Gagnants repris, nouveautés en même temps** : ce qui gagne donne 3 à 5 variantes, avec une seule chose changée à la fois. Dès qu'il y a des gagnants, environ la moitié des concepts du jour en reprennent un, et l'autre moitié est nouvelle.
- **La voix d'Estelle est choisie** (Pocket TTS de Kyutai, voix `pocket:estelle`, moteur `explainer.py`). Les explicatives « anneau européen » et « cathédrale » sont les modèles.
  - Mention dans la description : « Voix générée par IA (Pocket TTS, Kyutai) ». La voix d'Estelle est un enregistrement de Kyutai versé au domaine public (CC0, page des voix de Kyutai lue le 11 déc.), pas une voix CML-TTS comme on l'écrivait avant.
  - En anglais : « AI-generated voice (Pocket TTS by Kyutai; VCTK voice, CC BY 4.0) ». La voix Jane vient du corpus VCTK, qui demande d'être cité.
  - Jamais les voix « expresso » (`cosette`) : leur licence interdit l'usage commercial.
- **Chaque jour : 10 vidéos testées** (Rayane, 10 déc. 2026 : « J'aimerais 10 idées et vidéos par jour, tester et grow le plus possible »). Depuis le 11 déc., ces 10 vidéos sont 5 concepts en 2 langues (point ci-dessus). Les 10 idées vont dans `IDEES_EXPLICATIVES.md`, sourcées. Les 10 vidéos sont 10 essais différents (sujet, durée, accroche, style, heure, appel à l'action), répartis ainsi :
  - environ 6 reels sans voix de synthèse (texte et musique, ou la voix de Rayane), publiés seuls par l'outil en reels d'essai, à au moins 1 h d'écart : 15 h, 16 h 05, 17 h 10, 18 h 15, 19 h 30, 21 h, 22 h 15 ; un créneau du matin (8 h 30 ou 10 h) peut être testé une fois par semaine ;
  - environ 4 explicatives en voix d'Estelle, publiées elles aussi par l'outil en reels d'essai (règle du 11 déc. plus bas) ;
  - au moins 1 adaptation d'une vidéo virale (§0bis) parmi les 10.
  - Limite réelle : la banque de plans. À 10 vidéos par jour, les mêmes plans reviennent vite (la pause du 16 nov. venait de là). On varie le cadrage et l'ordre, on se sert des images libres de droits pour les explicatives (domaine public, avec « Illustration » au besoin), et la liste à filmer de chaque matin demande à Rayane au moins 10 nouveaux plans par semaine. On essaie plusieurs durées : **court** (20 à 30 s), **moyen** (35 à 45 s), **long** (60 à 90 s ; jamais plus de 3 min, la limite pour être montré aux non-abonnés).
- **Volume** : on publie le plus possible de contenu varié. La note sur 10 du §2 et la condition « une personne dans la première image » ne bloquent plus : la note est toujours calculée et notée, pour apprendre, mais elle n'empêche plus la publication. La limite de 3 reels d'essai par jour du §3 est levée. On garde : jamais le même fichier publié deux fois, et jamais deux reels qui partagent leur première image le même jour (Instagram les traite comme du contenu déjà partagé, §3).
- **Ce qui bloque toujours** (ça nuirait à l'entreprise ou c'est la loi) : un prix sous la fourchette approuvée ou tout nouveau prix sans Rayane ; un fait qui n'est pas dans `FAITS.md` ou sourcé ; un produit, un écran ou une photo d'une autre marque ; une image IA présentée comme une vraie pièce ; un schéma ou une maquette (règle du 29 nov.) ; une bague à l'auriculaire ; une vidéo de suivi client ; un client sans son accord écrit ; une mention de crédit non permise ; une chanson protégée dans le fichier ; un jugement entre diamant naturel et de laboratoire.
- **Voix IA : l'agent publie tout lui-même (Rayane, 11 déc. 2026 : « Poste tout pour moi… C'est tout le seul but, je paye pour ça, donc poste tout pour moi »)**. Remplace la règle du 10 déc. où Rayane publiait les explicatives d'Estelle dans l'app.
  - Les explicatives en voix d'Estelle sont publiées par l'outil (Supermetrics), en reels d'essai, comme les autres reels.
  - L'outil ne peut pas mettre l'étiquette « Infos IA » d'Instagram. Chaque description le dit donc en clair : « Voix générée par IA (Pocket TTS, Kyutai ; voix CML-TTS, CC BY 4.0) ». Instagram peut ajouter son étiquette lui-même ; une baisse de portée est possible, elle se lit dans le compte rendu (comparer les reels Estelle aux autres).
  - Estelle ne parle jamais au nom de Rayane (« je », « mon atelier ») : elle présente.
  - TikTok n'est pas dans notre forfait Supermetrics : sur TikTok, rien ne part tant que Rayane ne le publie pas lui-même.
- **Compte rendu quotidien** (dans `DONNEES.md`) : abonnés, vues, taux de saut, temps regardé, partages et envois, enregistrements, abonnements venus des reels ; ce qui a marché et pourquoi ; ce qui n'a pas marché et pourquoi ; les 10 essais du lendemain. Chaque format testé a sa ligne dans `BANQUE_FORMATS.md` (gagnant, à revoir, arrêté).
- **Auto-amélioration** : chaque jour, une leçon tirée d'une source de qualité (livre, cours gratuit, guide officiel, vidéo à plus de 500 000 vues dans la niche) est écrite dans la table `lecons` (domaine `video`), avec la source. Chaque dimanche, au moins une règle de ce fichier est ajoutée, resserrée ou retirée, avec la preuve chiffrée. Sources de départ dans `BANQUE_FORMATS.md`, §3.
- **Abonnés** : on ne les achète jamais (contraire aux conditions d'Instagram, ça fait chuter la portée, et c'est un service payant). On les gagne avec le contenu.

## 0bis. Adapter en français les vidéos virales d'ailleurs (Rayane, 10 déc. 2026)

Ses mots : « trouver les vidéos les plus populaires en anglais ou en espagnol, dans le même domaine que moi… les traduire en français, bien sûr en changeant quelques aspects… en le rendant personnel à moi… les hooks qui marchent, les trucs controversés… reproduire les vidéos au mieux que tu peux ».

- **Chaque jour, au moins 1 adaptation** parmi les 10 essais. La veille du jour cherche en anglais **et** en espagnol (ScrapeCreators, `tiktok/search-videos`, `most-liked`, 6 derniers mois ; requêtes du genre « engagement ring jeweler », « lab grown diamond », « anillo de compromiso joyero »). On garde les vidéos de bijoutiers à plus de 500 000 vues, en notant les partages (le meilleur signal) et la durée.
- **Lire avant d'adapter** : la transcription des 2 meilleures (Influencers.club, `content/details`, `transcript`, 20 crédits chacune : seulement pour celles qu'on adapte). Noter dans `BANQUE_FORMATS.md` : l'accroche mot pour mot, la structure, la durée, les vues et les partages.
- **Ce qu'on garde** : l'accroche (traduite et dite à la québécoise), la structure (liste, retournement, boucle ouverte, appel au partage), l'angle, même polémique.
- **Ce qu'on change toujours** :
  - les mots : réécrits en français, jamais une traduction mot pour mot ;
  - les images : seulement nos plans (`banque_plans`) ;
  - le son : notre musique libre de droits, ou la voix d'Estelle ;
  - les chiffres : vérifiés et sourcés à nouveau (un chiffre américain est retiré ou remplacé par un fait sourcé) ;
  - la fin : elle ramène à Beto (sur mesure, Rayane, consultation gratuite).
- **Jamais** : leurs images, leur audio, leur logo, leur nom de marque à l'écran, ni une « réaction » à leur vidéo. Instagram baisse la portée du contenu non original, et ce serait une atteinte au droit d'auteur. Un fait tiré de leur vidéo n'est jamais repris sans le revérifier.
- **Polémique permise** : une opinion franche sur les habitudes du marché (ex. la règle des « deux mois de salaire » vient d'une pub), sur la base de faits sourcés. **Jamais** : attaquer une marque ou un concurrent nommé, juger le naturel contre le laboratoire, ni dénigrer un client.
- **Chaque adaptation nomme sa source** dans son script (plateforme, langue, date, vues, partages) et dans `social_reels.notes`, pour comparer nos chiffres aux siens.
- Premières adaptations (10 déc. 2026) : `explainers/six_bagues.py` (« Combien de bagues ton chum doit t'acheter ? », d'après 674 k vues et 42 k partages en anglais) et `reels_adapt.py` `A01_indice` (« Je veux pas mettre de pression… », d'après 789 k et 822 k vues en anglais et en espagnol).

## 1. Diagnostic (16 nov. au 26 nov. 2026)

- **Les chiffres** : 60 reels d'essai publiés en 16 jours. Le meilleur a fait 165 vues ; la moitié des reels font moins de 29 vues. En tout : 2 partages et aucun abonnement venu d'un reel. Dans les 3 premières secondes, 60 à 98 % des gens passent leur chemin. Le temps moyen regardé est de 1 à 5 s, pour des reels de 9 à 31 s.
- **Ce que veulent dire 100 à 200 vues** : c'est la taille du premier petit public test qu'Instagram donne à un reel d'essai. Aucun de nos reels n'a réussi ce test : les gens passent trop vite, personne ne l'envoie à quelqu'un, donc Instagram ne le montre à personne d'autre.
- **Les 6 causes** (de la plus grave à la moins grave) :
  1. **Aucune personne à l'écran.** Presque tous nos reels montrent une bague seule sur fond noir. Ces reels perdent 80 à 98 % des gens dès le début (T1 à T5, B1 à B3, M02, S5). Ceux qui retiennent le mieux ont une idée qui concerne la personne : un mythe démonté (W05 : 49,6 % de saut, W06 : 55,4 %), un prix avec sa fiche (C_princesse : 49,2 %), un avis lu mot pour mot (T06 : 53,6 %).
  2. **Aucune raison de partager.** Rien dans nos reels ne donne envie de l'envoyer à quelqu'un : pas de question à trancher, pas de conflit, pas d'info surprenante. Or, pour Instagram, les envois en message privé sont le signal le plus fort pour montrer un reel à des non-abonnés.
  3. **La même séance partout.** Une seule bague (la marquise de Jobby) dans 10 reels, et les mêmes 41 plans dans des dizaines de montages. Pour Instagram, c'est du contenu répétitif, peu original.
  4. **Trop de volume, pas assez de qualité.** Publier 4 à 6 reels par jour a dispersé l'effort : chaque reel était moyen. Le volume ne sert à rien quand aucun reel ne passe le premier test.
  5. **La musique est générique.** Des pistes libres de droits, aucun son tendance, aucune voix.
  6. **L'accroche est faible.** La première seconde montre la bague avant de donner une raison de rester (« Marquise 4 carats », « Le feu d'une marquise »). Il manque une tension : une question, une erreur, un chiffre, un « tu ne vas pas croire… ».

## 2. Règles de qualité : le contrôle avant publication

**Remplacée le 27 déc. 2026.** L'ancienne note sur 10 donnait 8 ou 9 à des vidéos qu'un regard neuf note entre 2,5 et 6 : le producteur se notait lui-même. Partout où ce fichier dit « 8/10 », lire « au moins 8 oui sur 10, sans échec aux questions 1, 2 et 4 ».

**Qui juge** : un agent neuf qui reçoit seulement la planche à 1 image par seconde et le script. Jamais les notes de production, jamais le producteur. Le détail des 10 réponses va dans `social_reels.notes`.

| # | Question (oui ou non) | Bloque |
|---|---|---|
| 1 | Son coupé, chaque phrase est-elle montrée par son image ? | oui |
| 2 | Un visage, une main nue ou une vraie voix occupe-t-il au moins 30 % de la durée ? (rendu 3D de studio exempté) | oui |
| 3 | Dirait-on la première phrase à un ami ? | |
| 4 | En pause n'importe où, la légende est-elle une phrase lisible, affichée 2 s ou plus ? | oui |
| 5 | Aucun texte sur le sujet ni sur un bord, deux blocs au plus ? | |
| 6 | Zéro décor : ni coins, ni pastille, ni grain, ni compteur ? | |
| 7 | Un concurrent serait-il incapable de la publier en changeant le logo ? | |
| 8 | Aucun plan répété, ni vu dans les 10 dernières vidéos ? | |
| 9 | Le sujet est-il l'élément le plus clair de l'image, sans voile ajouté ? | |
| 10 | La fin conclut-elle l'idée, avec un appel de 2 s au plus, dit une seule fois ? | |

**Avant d'écrire** : script en deux colonnes, « ce qu'on dit » et « ce qu'on voit ». Une case vide = la phrase est coupée, ou le plan est à filmer.

**Étiquette IA** : toute voix, image ou vidéo réaliste faite par IA se publie avec `meta_direct.py prepare … --ia` (étiquette officielle d'Instagram). La mention dans la description ne suffit pas depuis le 2 déc. 2026.

Règles absolues (un seul manquement suffit pour bloquer la publication) : les faits viennent seulement de `FAITS.md` ; toujours « diamant de laboratoire » ; aucun écran d'une autre marque ; aucune image IA présentée comme une vraie pièce ; aucune mention de crédit sauf celles qui sont permises ; **aucun schéma, dessin ou maquette** de pierre ou de bague (Rayane, 29 nov. 2026 : « pas des mock-ups » ; seulement de vraies images, ou un rendu IA photoréaliste de qualité pro, marqué « Illustration » et validé par Rayane).

**Une personne dans la première image (règle resserrée le 29 nov. 2026, étendue au format A le 6 déc.)** : un reel ne sort pas si sa première image ne montre pas le visage de Rayane, ses mains au travail, ou une vraie main qui porte la bague à l'annulaire, même s'il a 8/10. Avant, c'était 2 points sur 10 ; c'est maintenant une condition. Preuve, semaine du 22 au 28 nov. : les 2 reels avec Rayane en première image (T06_avis_parfait, W02_EN_mistakes) ont fait **59,4 % de saut et 120 vues** en moyenne ; les 12 reels sans personne (ceux de plus de 5 vues) ont fait **89,6 % de saut et 53 vues**.

## 3. Volume

- **3 reels d'essai par jour au maximum**, chacun noté 8/10 ou plus. S'il n'y en a qu'un de bon, on n'en publie qu'un. Rayane veut « essayer le plus de choses » : les reels d'essai sont faits pour ça, parce qu'ils ne touchent pas les abonnés. Mais on n'essaie que des choses de qualité.
- Un concept nouveau sort en **3 versions qui ne changent que l'accroche** (texte et première image), **une seule version par jour, sur 3 jours** (resserré le 4 déc. 2026 ; avant : sur 1 ou 2 jours). On garde l'accroche qui gagne.
  - **Preuve (4 déc. 2026)** : les 3 reels d'essai qui reprenaient les plans d'un reel publié le même jour n'ont jamais été distribués : `F03b` (0 vue à 3,5 jours), `R01c` et `R01a` (0 vue à 14 et 16 h), alors que la première version du même jour, `R01b`, a eu 31 vues. Instagram traite une deuxième version des mêmes plans, le même jour, comme du contenu déjà partagé.
  - Jamais deux reels qui partagent des plans le même jour, qu'ils soient d'essai ou normaux. La version suivante change aussi la première image (un autre plan d'ouverture).
- Les reels déjà programmés qui ne passent pas le contrôle restent publiés tels quels (on ne les retire pas de la file), mais on ne monte plus jamais rien sur ce modèle.

## 4. Musique

- Aucune chanson protégée ne va dans le fichier vidéo. On ne télécharge jamais une chanson depuis un site pirate. Une chanson collée dans le fichier ne compte pas comme un « son tendance » pour Instagram : elle risque d'être coupée ou bloquée.
- **Son tendance** : pour le meilleur reel du jour, l'agent prépare une version sans musique (`_APP`), coupée sur le tempo d'une chanson tendance qu'il nomme. Rayane la publie dans l'app avec cette chanson, en reel d'essai ou en reel normal. Ça lui prend environ 1 minute.
- Les reels publiés par l'outil gardent une piste libre de droits moderne, ou mieux, la **voix de Rayane**.
- **À tester** : depuis juin 2026, l'Audio API de Meta permet d'ajouter par l'API un son de la bibliothèque autorisé pour les tiers (`audio_configuration`, recherche `/ig_audio` ; sans requête, elle renvoie les sons tendance). Il faut un compte Business relié à une page Facebook. Il faut encore vérifier si ça marche pour les reels d'essai et si Supermetrics l'expose. On teste sur 1 reel dès que l'accès Meta officiel (utilisateur système) fonctionne. Source : developers.facebook.com/documentation/instagram-platform/content-publishing/audio-api.

## 5. Boucle d'amélioration automatique

- **Chaque jour** (production quotidienne) : on relève les chiffres. On classe chaque reel sur 3 signaux : taux de saut à 3 s, temps regardé ÷ durée, envois et partages ÷ portée. On note ce qui a marché ou pas dans `social_reels.lesson`, en une phrase.
- **Chaque dimanche** :
  1. On compare les 3 meilleurs et les 3 pires reels de la semaine. On écrit une leçon par variable : accroche, première image, humain, durée, son, sujet.
  2. On modifie ce fichier : une règle ajoutée, retirée ou resserrée, avec la date et la preuve chiffrée.
  3. On ne teste qu'**une seule variable à la fois** par série de 3 versions.
  4. On fait une veille : 2 recherches de vidéos à plus de 500 000 vues dans la niche. On en tire au moins 1 nouvelle idée de format, ajoutée au §6.
- **Seuils** : un format qui reste sous 300 vues 3 fois de suite est arrêté. Un reel qui dépasse 1 000 vues donne 3 nouvelles versions dans la semaine. Les seuils montent quand la médiane de la semaine les dépasse ; ils ne baissent jamais.

## 6. Formats autorisés

Seuls ces formats peuvent être montés. Chacun vient des vidéos de bijoutiers à plus d'un million de vues (§7). Un format arrêté par la boucle (§5) sort de la liste, avec la date.

| # | Format | Durée | Ce qu'on voit à 0 s | Son | Ce qu'il faut de Rayane |
|---|---|---|---|---|---|
| A | **Boucle produit portée** (resserré le 6 déc. 2026) : la bague **à l'annulaire d'une vraie main** (accord écrit), qui bouge vers la lumière, 2 ou 3 plans, au plus une ligne de texte. La fiche complète va dans la description, avec « Enregistre-la pour plus tard ». La version « bague seule sur fond noir » est arrêtée (preuve sous le tableau). | 5 à 12 s | La main qui porte la bague, l'éclat déjà en mouvement | Son tendance ajouté dans l'app (version `_APP`, publiée par Rayane) | Une main qui porte la bague (accord écrit) ; les plans du plateau tournant seulement en 2e ou 3e plan |
| B | **Prix d'abord** : le prix est le premier texte, puis la bague portée ou en macro. | 12 à 15 s | « 2 300 à 2 400 $ + taxes » en gros | Son tendance | Une bague qui correspond exactement au prix |
| C | **POV d'envie** : « POV : tu voulais une bague que personne d'autre n'a… », puis le rendu 3D, puis la vraie bague. | 9 à 20 s | Le texte POV sur le plus beau plan | Son tendance | Un vrai rendu 3D de MatrixGold et la bague finie |
| D | **Comparaison** : « 1, 2 ou 3 carats ? » ou « ovale ou marquise ? », même cadrage, 2 s chacune, la question reste à l'écran. | 6 à 12 s | La question | Son tendance | Des pierres ou des bagues sur l'annulaire |
| E | **Explication parlée** : Rayane parle dès 0 s. Les modèles : classement de 1 à 10 dévoilé dans le désordre (2,5 s par élément) ; « 4 erreurs à éviter » (8 s par élément) ; question puis « tu penses que c'est… ? Non : … » ; mythe démonté. Pas d'intro, pas de logo. | 30 à 80 s | Le visage de Rayane qui pose la question | Sa voix, et une musique très basse | Le visage et la voix |
| F | **Avant le oui** : la fin d'abord (la main qui porte la bague), puis « 48 h plus tôt… » : le rendu 3D, la fonte, le sertissage, la remise. | 15 à 25 s | La bague portée | Son tendance ou voix | Des plans de l'atelier, avec l'accord du client |
| G | **Mème de joaillier** : « Client : “quelque chose de simple” / Moi, révision 3 du rendu ». | 7 à 9 s | Le texte du mème | Son tendance | Rien, ou une réaction de Rayane |
| H | **Histoire d'un client** : le prénom (avec son accord écrit), ce qui était en jeu, la bague. | 45 à 90 s | La phrase d'enjeu dite par Rayane | Sa voix | La voix ou le visage, et l'accord écrit du client |
| I | **Le joaillier note vos bagues** (ajouté le 29 nov. 2026) : Rayane face caméra, la photo d'une bague derrière lui, une note sur 10 et un conseil par bague, toujours avec bienveillance (jamais se moquer). Seulement des photos envoyées par leur propriétaire, avec son accord écrit. Tant qu'on n'en a pas : « Je note les 6 styles de bague » (solitaire, halo, halo caché, trois pierres, éternité, vintage) avec nos propres photos ou schémas. Fin : « Envoie-moi la tienne en message. » | 30 à 90 s | Le visage de Rayane et la première photo | Sa voix | Le visage et la voix |
| J | **Des mains aux tiennes** (ajouté le 30 nov. 2026) : la bague finie tenue dans les mains de Rayane, puis passée à la main qui la porte à l'annulaire (cliente ou proche, avec son accord écrit), au plus une ligne de texte, puis « Tu dirais oui ? ». Jamais une bague enfilée sur un doigt du gant noir ni à l'auriculaire. | 10 à 15 s | Les mains de Rayane qui tiennent la bague | Son tendance ajouté dans l'app | Ses mains, la bague finie, une main qui la porte (accord écrit) |
| K | **Sans filtre** (ajouté le 1er déc. 2026) : la même bague filmée au studio, puis à la lumière du jour, à l'annulaire ou tenue par Rayane, avec le texte « La vraie bague, sans filtre ». Répond à la peur n° 1 des acheteurs en ligne : « elle ne ressemblera pas à la vidéo ». | 10 à 15 s | La main qui porte la bague à la lumière du jour | Son tendance ajouté dans l'app | Une prise de la bague à la lumière du jour, sur une vraie main (accord écrit) |
| L | **Vrai ou faux ?** (ajouté le 6 déc. 2026) : Rayane, face caméra, passe un diamant de laboratoire au testeur de diamants, ou le montre à la loupe : « Un diamant de laboratoire, c'est un vrai diamant ? » On voit le vrai résultat de l'appareil, puis une phrase tirée de `FAITS.md` (« du carbone pur, de dureté 10 »). Jamais un résultat raconté sans être filmé, jamais un mot contre le diamant naturel. | 15 à 30 s | Le visage de Rayane et la pierre dans la pince | Sa voix | Le visage, la voix, un testeur ou une loupe, et une pierre de labo |

**Format A sur fond noir arrêté (6 déc. 2026, seuil du §5)** : nos 3 derniers reels de bague seule sur fond noir, avec une piste libre de droits, sont restés sous 300 vues : `N02_rose_natif` 109 vues (70 % de saut), `F03_six_bagues` 209 (75,6 %), `R01b_rose_ou_blanc` 31 (72,4 %). Dans la veille du même jour (TikTok, 3 derniers mois, « engagement ring sparkle macro ring reveal »), les boucles à plusieurs millions de vues montrent toutes la bague **portée**, avec un son original ou tendance : @slafontaine (5 253 abonnés), 6 s, 11,1 M ; @stellae218 (341 abonnés), 5,7 s, 5,8 M ; @j.lacole (1 503 abonnés), une marquise, 8 s, 4,1 M ; @morganajewelry (43 460), 9 s, 21,9 M ; @princessbridediamonds (381 800), 12 s, 5,0 M. Depuis ce changement, le format A demande lui aussi une personne (une main qui porte la bague) : l'exception du §2 ne vaut plus.

Source du format L (veille du 6 déc., TikTok, 3 derniers mois, « lab grown diamond myth jeweler explains ») : @milestonesfinejewelry (476 500 abonnés), « Il pensait avoir un diamant naturel de 1 ct… », la joaillière vérifie la pierre devant lui, 93 s, 4,3 M ; @doolapeep628 (5 757 abonnés), labo ou naturel, 74 s, 3,2 M ; @tclabdianmond (6 891), un bloc de diamant de laboratoire, « devine combien de carats on en tire », 61 s, 2,1 M ; @quietly.emily (12 344), « j'ai fait vérifier mon diamant de labo de 4 ct par mon joaillier », 156 s, 973 k. Ça confirme notre meilleure niche (§8, n° 1 : W05 et W06, 49,6 % et 55,4 % de saut).

Source du format I (veille du 29 nov., TikTok, 3 derniers mois) : @michaelsjewelers_nj (10 500 abonnés) « Montrez-moi vos bagues » : 1,17 M de vues et 14 700 enregistrements ; la série « Rating your engagement rings » de @dougthejeweler (20 400 abonnés) : 400 000 à 731 000 vues par épisode ; @jonnyritz (14 300 abonnés) en est à la 22e partie.

Source du format J (veille du 30 nov., TikTok, 3 derniers mois, recherche « custom engagement ring cad to real ») : @tmcfinejewellers (254 700 abonnés), « What we mean when we say from our hands to yours… Would you say “yes”? », 15 s, 7,8 M de vues, 57 750 partages et 54 600 enregistrements. La vidéo n'a pas été vue (CDN bloqué) : le format est tiré de sa description et de sa durée. Dans la même recherche, @princessbridediamonds (380 500 abonnés), 12 s sur les détails d'une bague personnalisée par le client : 4,9 M de vues et 70 500 partages (format A) ; @massoyanjewelers, l'histoire de Sabrina et de la bague de sa grand-mère, 75 s : 7,0 M de vues (format H).

Source du format K (veille du 1er déc., TikTok, 3 derniers mois, « jeweler hands engagement ring reveal ») : @thebijoulab (123 000 abonnés) répond à un commentaire « ma bague ne ressemblait pas du tout à la vidéo », 14 s, 2,0 M de vues et 23 700 enregistrements. Dans la même recherche : @aleni.diamond.cus (22 500 abonnés), « POV: You wanted a 5CT ring… but one ring still didn't feel complete », 12 s, 3,25 M de vues et 27 700 partages (format C).

Preuves ajoutées aux formats G et B (veille du 2 déc., TikTok, 3 derniers mois, « engagement ring under 2000 lab diamond ») : @lajoyajewelry (11 750 abonnés) répète des mèmes de 7 à 9 s sur le diamant de laboratoire, avec son tendance, de 199 k à 4,0 M de vues (format G) ; @diamondwisevirginia (19 590 abonnés), « Just one paycheck! This 1.75ct radiant… only $2000 including tax! », 7 s, 560 k (format B : le prix cadré par rapport au budget, avec son tendance, jamais un prix seul sur une bague seule).

Preuves ajoutées aux formats D et G (veille du 9 déc., TikTok, 3 derniers mois, « carat size comparison on hand engagement ring », 1 crédit) : @withrenee (2 972 abonnés), « 1, 3, or 5? », les pierres sur la main, 11 s, 1,7 M de vues et 15 600 partages (format D) ; @lucenjuri (704 abonnés), « Nouvelle règle : chaque année qu'il te fait attendre, un carat de plus », 13 s, 623 k (format G, un mème sur la bague portée) ; @lajoyajewelry, « Help 😅 », 7 s, 945 k (format G). Aussi : @created.rings (92 661 abonnés) donne un prénom à un modèle d'anneau (« le Kat Band », du nom de la designer qui l'a dessiné pour son propre mariage), 7 s, 2,2 M : ça rejoint « nommer notre façon de faire » (§10, point 3). Toutes ces vidéos montrent la bague **portée**.

**Ce qui est interdit** : les reels de prix seuls sur une bague seule, sans son tendance (série C_, 4 à 124 vues) ; les montages de 20 à 30 s sans voix ; la comparaison avec le site d'une autre marque (une marque à l'écran est interdite).

## 7. Étude des vidéos à plus d'un million de vues (TikTok, juin à nov. 2026)

Méthode : 8 recherches ScrapeCreators. On a gardé 48 vidéos de bijouterie à plus d'un million de vues ; la liste complète est dans `scratchpad/tiktok/jewelry_1m.tsv`. La recherche Instagram de l'outil ne trie pas par vues : l'étude ne porte donc que sur TikTok. Ce qui concerne l'image elle-même est déduit des descriptions et des transcriptions.

- **La taille du compte ne bloque pas** : 17 des 48 vidéos viennent de comptes de moins de 20 000 abonnés, et 5 de comptes de moins de 3 000.
- **Les formats** :
  - Boucle produit en macro : 23 vidéos sur 48, 2,4 M de vues en moyenne. Elles durent 7 à 23 s (environ 12 s le plus souvent), 22 sur 23 ont un son ajouté, aucune n'est parlée, et la fiche est dans la description.
  - Explications parlées : 6 vidéos, 2,8 M en moyenne, 30 à 287 s. La voix commence dès 0 s.
  - POV d'envie : 5 vidéos, 7,5 M en moyenne, 9 à 22 s.
  - Prix en premier : 6,4 M en moyenne, avec le meilleur taux d'enregistrement (2,1 %).
  - Mème : 10,3 M en moyenne, avec le meilleur taux de partage (2,9 %).
  - Comparaison « 1, 3 ou 5 ? » : 2,7 M en moyenne.
- **Les explications** : la première parole arrive entre 0,00 et 0,18 s. Exemples :
  - Une question, puis « tu penses D ? Non, F », puis le plus gros chiffre à la fin (@nextdoorjeweler, 9,5 M).
  - Un classement de 1 à 10, 2,5 s par forme (@elijewelry.mi, 2 400 abonnés, 1 M).
  - « 4 pierres à éviter », 8 s par pierre (@contesetjoyaux, en français, 1,4 M).
  - Une affirmation provocante, puis « envoie ça à ta blonde » : 5,5 % de partages (@alexclick_, en français).
- **Les bagues portées par des clientes**, de 7 à 12 s avec un son ajouté, ont fait 3 à 10,8 M de vues, dont une sur un compte de 463 abonnés.

## 8. Les niches à viser (une à la fois, 3 accroches par niche)

1. Diamant de laboratoire : mythes et vérités (notre meilleure niche : W05 et W06).
2. Les formes allongées : marquise et ovale.
3. Halo caché et pierre secrète dans l'anneau.
4. Diamants de couleur : rose, jaune, bleu, vert.
5. Le gars qui prépare sa demande : budget, taille, secret.
6. Prix et transparence, au Québec : « ce que 2 400 $ t'achète ».
7. Montréal et le français : « bague de fiançailles Montréal », un joaillier qui parle français.

## 9. Objectif réaliste pour les 2 prochaines semaines (27 nov. au 11 déc.)

Rayane vise « 10 clients des reels d'ici 2 semaines ». Avec 237 abonnés et environ 100 vues par reel, c'est très peu probable. Ce qui est réaliste si les règles marchent :
- 1 ou 2 reels qui passent 1 000 vues (aujourd'hui, notre record est 165) ;
- 10 conversations en message privé venues d'Instagram ;
- 3 à 5 consultations réservées venues d'Instagram ;
- 1 à 3 dépôts.

Les leviers gratuits qui s'ajoutent aux reels :
- le « commentaire → message » de Meta Business Suite, avec le mot-clé « BAGUE » ;
- une story par jour, avec un sondage ;
- les 3 meilleures publications épinglées ;
- répondre à chaque commentaire dans l'heure ;
- la recherche par IA : Sébastien a trouvé Beto Jewelry par ChatGPT.

## 10. Méthode Schwartz : la fiche obligatoire avant chaque reel et chaque pub (28 nov. 2026)

Tirée de *Breakthrough Advertising* (Eugene Schwartz, 1966, chapitres 1 à 3 et 8), à la demande de Rayane : « implémente ça dans les pubs et la structure de nos publicités pour plus s'accrocher ». Avant de monter un reel ou une pub, on écrit cette fiche dans `social_reels.notes` (ou dans DONNEES.md pour une pub). **Sans fiche, pas de note sur 10, donc pas de publication.**

1. **Quel désir existant ?** On ne crée jamais le désir : on le dirige vers Beto. Les désirs du marché, par ordre de force :
   - réussir la demande : qu'elle dise oui en pleurant, qu'elle la montre à tout le monde ;
   - avoir une bague que personne d'autre n'a ;
   - avoir une grosse pierre sans se ruiner ni se faire avoir ;
   - être fier de ce qu'on porte toute sa vie (histoire, symbole, détail caché).
2. **À quel niveau de conscience on parle ?** C'est ce qui décide de la première seconde.

   | Niveau | Qui | Première seconde | Format (§6) |
   |---|---|---|---|
   | Ne sait rien | Le gars qui ne pense pas encore à la bague | Une situation où il se reconnaît, une émotion, une histoire. Jamais le produit d'abord. | H, F, G |
   | Connaît le problème | « Je ne connais rien aux diamants, j'ai peur de me faire avoir » | Le problème dit tout haut | E (erreurs, mythes) |
   | Connaît la solution | Sait que le sur-mesure ou le labo existent | Une comparaison, une explication, notre façon de faire nommée | D, E |
   | Connaît Beto | Nous suit, a vu une pub | La preuve : vraies bagues, avis, étapes, le visage de Rayane | A, H, avis |
   | Prêt à acheter | A demandé un prix | L'offre : dépôt de 250 $ crédité, « commandez avant le 11 décembre » | B, pub de reciblage |

   Les publics froids des pubs et les non-abonnés des reels d'essai sont presque tous aux deux premiers niveaux : **une pub ou un reel d'essai ne commence jamais par la bague et le prix**.
3. **À quel stade est le marché ?** La bague de fiançailles à Montréal est au **stade 4 ou 5** : tout le monde promet « sur mesure, qualité, bon prix, diamants de laboratoire ». Répéter la promesse ne marche plus. Il reste deux leviers :
   - **Nommer notre façon de faire** (stade 3 et 4) : « le premier rendu 3D avant même la rencontre », « ta bague en 3D en 48 h », « le pont signature » (voir §11, les termes inventés). Toujours une chose vraie, tirée de `FAITS.md`.
   - **L'identification** (stade 5) : Rayane, le jeune joaillier montréalais qui parle à la caméra, et les vrais clients dans lesquels le spectateur se reconnaît.
4. **Le travail de la première seconde** : faire voir la troisième seconde, rien d'autre. Elle ne vend pas, elle ne montre pas forcément la bague.
5. **Une technique principale par reel**, parmi les 7 du livre :
   - *Intensifier* : la bague en action, la preuve (loupe, certificat IGI, comparaison) ;
   - *Faire se reconnaître* : le rôle qu'il veut jouer (« le gars qui a réussi sa demande ») ;
   - *Bâtir la croyance pas à pas* : partir de ce qu'il croit déjà ;
   - *Redéfinir* : enlever une objection (« le labo, c'est un vrai diamant ») ;
   - *Nommer le mécanisme* : expliquer comment on fait ;
   - *Éliminer les autres options* : pourquoi pas la bijouterie de centre commercial (jamais un nom de marque) ;
   - *Emprunter la crédibilité* d'un format de confiance : un guide, une réponse à une question.

## 11. Étude des créateurs qui ont percé en montrant leur visage et leurs clients (28 nov. 2026)

Point de départ : les reels envoyés par Danny (client, nov. 2026), qui mènent à deux comptes. Ensuite, une recherche TikTok (« jeweler client story custom engagement ring », les plus aimées des 3 derniers mois). Les chiffres sont ceux du 28 nov. 2026.

**@itsjamesly_ (James Ly, joaillier sur mesure, marque MINHÈ)** : il parle à la caméra, en son original, souvent de 60 à 100 s.
- Son meilleur reel : 2,08 M de vues (« tous les anneaux de cette vidéo, sauf 2, je les ai faits »), et un autre à 462 k.
- Il **invente des termes** : « bridge mural », 106 k vues, avec en légende « j'ai inventé ce terme, voyons s'il prend ».
- Des **opinions** (« hot take », 104 k), des **listes** (« Take notes!! », 67 k ; « les endroits où cacher un détail qui a du sens », 96 k), des vidéos pour un client qui est un ami (25 k), la boîte de sa marque (73 k), « un reel fait à 3 h du matin » (173 k).

**@smirostudio (Smiro Studio, joailliers privés)** : 1 400 à 90 000 vues.
- « Is this hot or not?? » : 89,5 k vues.
- La vue du dessus d'un panier tulipe, avec une chanson : 89,9 k.
- « Lab or natural? On a sorti les vrais chiffres » : 10,6 k.
- Ils lisent 5 avis de clients au hasard, à la caméra, pour la première fois.
- « Celui-ci est pour les chums qui ne savent pas quoi offrir à Noël ».

**Les histoires de clients sur TikTok (3 derniers mois)** :
- @diamondrensu, **7 480 abonnés** : « Et si elle l'aimait, lui, mais détestait la bague ? On a gardé le diamant et changé tout le reste. » 16 s, **4,38 M de vues**, 24 000 partages.
- @diamontejewelers, **7 949 abonnés** : « Faire une bague de fiançailles, c'est spécial… la faire pour sa fille, c'est autre chose. » 59 s, **1,56 M**.
- @akkcento, **3 794 abonnés** : « Tu donnes combien à cette alliance d'homme assortie à la bague ? » 5 s, **659 k**, 30 000 partages.
- @massoyanjewelers : « Sabrina voulait mettre un diamant de 5 ct dans la bague de sa grand-mère sans perdre le dessin d'origine. Il y a 10 ans, ça aurait coûté… » 75 s, voix, 6,8 M.
- @brooker_brothers : « Tu porterais un 5 carats ? Regarde-moi la fabriquer de A à Z » (2,96 M) ; « J'ai creusé le siège et serti la pierre si bas qu'elle touche presque le doigt » (1,95 M). Voix du joaillier, 70 s.
- @prestigiojewelers : « Arrête de payer trop cher dans les grandes bijouteries de centre commercial », 98 s, voix, 1,78 M, 35 000 partages.
- @thebijoulab : la réponse à une cliente déçue qui disait que sa bague ne ressemblait pas à la vidéo. 14 s, 1,98 M.

**Ce qu'ils font tous** :
1. **Un visage et une voix**, presque toujours en son original. Les longs formats parlés (60 à 100 s) passent quand la première phrase accroche.
2. **Une histoire avec un enjeu dès la première phrase** : un conflit (« elle détestait la bague »), un lien (« pour ma fille », « pour un ami »), un défi (« sans perdre le dessin de sa grand-mère »).
3. **La demande du client racontée comme une mission**, puis le résultat. C'est le format H, que nous n'avons encore jamais publié.
4. **Un terme à eux** (« bridge mural ») qui les rend reconnaissables : c'est le « mécanisme nommé » de Schwartz.
5. **Une question qui fait voter** (« hot or not ? », « tu lui donnes combien ? », « lab ou naturel ? ») : ces vidéos font le plus de partages.
6. **La transparence** : avis lus à la caméra, vrais chiffres, réponse à une critique.

**Ce qu'on applique tout de suite** :
- Le format H passe en priorité n° 1, avec l'accord écrit du client (§6 du brief : visage, mains, ou voix seulement). Gabarit de la première phrase : « [Prénom] voulait [demande inhabituelle]. [Le problème ou le défi]. » Ensuite le rendu 3D, la fabrication, le résultat, et la fin : « Toi, tu mettrais quoi sur la tienne ? »
- **Le premier candidat : la bague de Danny.** Il a demandé 4 volcans calmes et un coucher de soleil d'un côté du pont, des fleurs de l'autre, en relief 3D, sur un anneau qui se sépare en deux sous la pierre. C'est exactement le « bridge mural » qui a fait 106 k chez James Ly, et c'est son histoire à lui. Il faut son accord, après sa demande si c'est une surprise.
- **Notre terme à nous** : « le pont signature », pour le dessin personnel sous la pierre. On l'utilise dans chaque reel où il apparaît. Rayane valide le nom avant la première publication.
- **Les questions qui font voter** dans les formats A et D : « Hot or not ? », « Tu lui donnes combien sur 10 ? », « Jaune ou blanc ? ».
- **Les avis lus par Rayane à la caméra**, à partir des vrais avis Google (déjà le format de nos meilleurs reels : T06, 53,6 % de saut).

## 12. Structure des pubs Meta (méthode Schwartz, 28 nov. 2026)

Le budget, les pauses et les nouvelles pubs restent à Rayane (« go pubs »). Cette structure sert à préparer les propositions.

- **Public froid** (personnes qui ne connaissent pas Beto) : 2 ou 3 pubs au maximum, chacune pour **un seul niveau de conscience**.
  - *Ne sait rien* : une histoire de client (format H, 20 à 40 s, sa voix ou celle de Rayane), qui finit sur « Consultation gratuite, à Montréal ou en vidéo ».
  - *Connaît le problème* : Rayane face caméra, « 3 erreurs avant d'acheter une bague » ou « Labo, un faux ? » (format E, 30 à 45 s).
  - *Connaît la solution* : « Ta bague en 3D en 48 h, avant même qu'on se rencontre » (le mécanisme nommé), puis les vraies bagues.
- **Reciblage** (personnes qui ont vu 50 % d'une vidéo, visité le site ou suivi le compte) : la preuve et l'offre : avis Google, vraies bagues, « dépôt de 250 $ crédité à 100 % », « commandez avant le 11 décembre ». **C'est seulement ici qu'on met un prix.**
- **Le texte de chaque pub** suit le même ordre : le désir ou la situation → le problème → la façon de faire de Beto (nommée) → la preuve → l'appel (consultation gratuite).
- **Ce qui explique nos résultats** : « Rayane en ville » marche parce qu'elle montre le visage de Rayane (identification, stade 5). « Marquise 2 ct, 2 600 $ » et « Collection avec prix » montrent la bague et le prix à un public froid, qui n'est pas prêt. Ce sont les plus faibles (1,7 % de clics, aucun lead).
- **Prochaines pubs à tourner**, par ordre :
  1. L'histoire de Danny (avec son accord).
  2. « Labo, un faux ? », Rayane face caméra.
  3. « Ta bague en 3D avant même qu'on se rencontre ».
  Chaque pub sort en 3 accroches différentes.
