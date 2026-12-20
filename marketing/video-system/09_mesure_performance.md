# 09. Mesure de la performance : des vues jusqu'aux ventes

Rédigé le 20 déc. 2026 pour Beto Jewelry. Ce cadre réutilise ce qui existe déjà (table `social_reels`, `funnel_events`, fiches `clients`, vues `v_ventes` et `v_canaux`, Supermetrics). Il ne demande aucun changement à la base. Les barres de résultats viennent de `marketing/reels-sprint/01_STRATEGY/social_media_strategy.md` et du §10 de `docs/business-ops-brief.md`.

Étiquettes : **[Établi]** = source officielle, calcul ou nos chiffres ; **[Hypothèse à tester]** = notre pari.

## 1. Chaque chiffre : ce qu'il veut dire, où on le lit

| Chiffre | Ce que c'est | Où on le lit |
|---|---|---|
| **Vues** | Nombre de lectures du reel. Une même personne peut compter plusieurs fois. | Instagram Insights par Supermetrics, noté dans `social_reels.metrics` et `views_public` |
| **Portée** | Nombre de comptes différents qui ont vu le reel. | `social_reels.metrics` |
| **Temps moyen regardé** | Secondes regardées en moyenne par lecture. | `social_reels.metrics` |
| **Taux de saut** | Part des vues quittées dans les 3 premières secondes. Instagram le donne comme une estimation. | `social_reels.metrics` |
| **Rétention** | La courbe : combien de gens sont encore là à chaque seconde. | Dans l'application, sur la fiche du reel. On la résume par le taux de saut et le temps moyen. |
| **Complétion** | Part du reel regardée : temps moyen divisé par la durée. Ce n'est pas la part des gens qui finissent. | Calcul à partir de `metrics` et de la durée du reel |
| **Envois (partages)** | Fois où le reel est envoyé à quelqu'un. On lit surtout les envois divisés par la portée. | `social_reels.metrics` |
| **Enregistrements** | Fois où le reel est gardé pour plus tard. | `social_reels.metrics` |
| **J'aime** | À lire divisés par la portée. | `social_reels.metrics` |
| **Commentaires** | Nombre de commentaires. Leur contenu compte plus que leur nombre. | `social_reels.metrics`, et lecture dans l'application |
| **Abonnements gagnés** | Abonnements venus de ce reel (`media_follows`). | `social_reels.metrics` |
| **Visites du profil** | Fois où quelqu'un ouvre la page @betojewelry. | Instagram Insights du compte ; noté dans le rapport de la semaine |
| **Visites du site** | Arrivées sur betojewelry.com par un lien qui porte des paramètres UTM (bio, stories). | Étapes du formulaire dans `funnel_events` (anonymes) ; la provenance est écrite dans `clients.attribution` à l'envoi du formulaire |
| **Messages privés** | Conversations ouvertes par un client sur Instagram. | Boîte Instagram, comptés à la main chaque semaine ; le client est noté « Instagram » dans `clients.source` |
| **Lead qualifié** | Une personne qui a donné de quoi préparer une soumission (type de bijou, pierre, carat ou budget, ou photo d'inspiration), ou qui a réservé. | Fiches `clients` dont `source` ou `attribution` nomme Instagram, TikTok ou YouTube |
| **Consultations** | Rencontres réservées, puis faites. | `clients.status` (`consultation_reservee`, `consultation_faite`) et `consultation_at` |
| **Dépôts** | Dépôt de design de 250 $ payé. | Statut `depot_recu` ; paiement écrit par Stripe dans `payments` |
| **Revenu attribué** | Ventes des clients dont la provenance est le canal vidéo. | Vues `v_ventes` et `v_canaux`. La marge reste interne. |

**TikTok et YouTube.** Leurs chiffres se lisent dans chaque application (TikTok Analytics, YouTube Studio) et se notent à la main dans le rapport de la semaine. Sur YouTube, on suit « Vues par rapport aux vidéos balayées » et les vues engagées [Établi]. On ne compare jamais les vues d'une plateforme à celles d'une autre : elles ne sont pas comptées de la même façon.

**Limite de l'attribution.** `clients.attribution` est écrite une seule fois, à la première provenance connue. Un client qui a vu dix reels puis nous a trouvés sur Google compte pour Google. À la consultation, demander « Où nous avez-vous connus ? » et le noter dans la fiche.

## 2. Chiffres de vanité, chiffres d'affaires

| Niveau | Chiffres | À quoi ils servent |
|---|---|---|
| 1. Attention | Vues, portée, J'aime | Savoir si la vidéo est montrée. Seuls, ce sont des chiffres de vanité. |
| 2. Intérêt | Temps regardé, taux de saut, envois, enregistrements, visites du profil, abonnements | Savoir si la vidéo est bonne. C'est ici qu'on règle le montage. |
| 3. Affaires | Messages privés avec photo, leads qualifiés, consultations, dépôts, revenu attribué | Savoir si la vidéo rapporte. C'est le seul niveau qui justifie le temps investi. |

Règle : un format est « bon » s'il fait bouger le niveau 2 en deux semaines et le niveau 3 en 60 jours. Un reel à 600 vues qui n'amène ni envoi ni message n'est pas un succès d'affaires.

## 3. Diagnostic d'une vidéo faible

Partir du haut. S'arrêter au premier symptôme qui correspond.

| Symptôme | Cause probable | Correctif |
|---|---|---|
| Taux de saut au-dessus de 70 % | La première image n'accroche pas : texte seul, plan lent, logo d'abord | Changer seulement la première image : la bague qui brille ou le visage de Rayane, une phrase de 7 mots au plus |
| Taux de saut correct (sous 65 %), mais moins de 5 s regardées | Le milieu est mou : la promesse de l'accroche arrive trop tard | Raccourcir ; mettre la réponse plus tôt ; une idée par plan |
| Bon temps regardé, peu de vues | Sujet trop étroit, reel trop proche d'un autre, mauvais créneau | Un plan jamais publié ; publier à 19 h 30 ; vérifier « État du compte » dans l'application |
| Bien regardé, aucun envoi ni enregistrement | Rien à partager ni à garder | Rendre la vidéo utile (prix clair, comparaison) et finir par « envoie-la à… » |
| Envois, mais ni visite du profil ni abonnement | On ne sait pas qui parle | Montrer Rayane, dire « joaillier à Montréal », finir par « suis-moi pour la suite » |
| Visites du profil, mais aucun message ni clic | Le profil ne convainc pas | Revoir la bio, les trois publications épinglées (qui est Rayane, un prix clair, les avis), le lien |
| Des messages, mais peu qualifiés | La vidéo attire trop large | Nommer Montréal, le modèle et la fourchette de prix sur la première carte ; parler français |
| Des leads, mais pas de consultations | Réponse trop lente ou trop vague | Répondre le jour même ; offrir les deux chemins (soumission ou consultation) |
| Des consultations, mais pas de dépôts | Ce n'est plus un problème de vidéo | Regarder le suivi de vente dans le CRM |
| Beaucoup de vues, taux de saut au-dessus de 80 % | Vues « vides » : montré à beaucoup, regardé par peu | Ne pas compter ce reel comme un gagnant ; garder le sujet, refaire l'ouverture |

## 4. Cadre de test : une seule chose à la fois

**Les six variables, dans cet ordre** (les premières bouchent les plus gros trous) :
1. L'accroche : première image et première phrase.
2. L'audio : voix de Rayane, vrais sons de la bague, ou musique.
3. La durée : 8 s contre 20 s.
4. La structure : résultat d'abord, ou question d'abord.
5. L'appel à l'action.
6. Le style visuel : fond, cadrage, quantité de texte.

**Comment se passe un test**
- Écrire l'hypothèse avant, dans la ligne du reel (`concept`, `hook`) : « Si la bague brille dès la première image, le taux de saut baisse. »
- Deux versions qui diffèrent sur une seule chose. Chacune sur un plan jamais publié.
- Même créneau, deux jours de suite ; la semaine suivante, on inverse les jours.
- Lecture à 72 heures, jamais avant.
- Écrire la leçon dans `social_reels.lesson`, même quand la réponse est « pas de conclusion ».
- Un seul test à la fois.

## 5. La vérité sur nos petits nombres

Nos reels font environ 50 vues, avec une médiane d'environ 30. À ce niveau, **la plupart des écarts entre deux reels sont du bruit**.

**Taux de saut : la marge d'erreur d'un reel** [Établi : calcul, marge à 95 % autour de 71 %]

| Vues | Marge | Un reel à 71 % est en réalité entre |
|---|---|---|
| 50 | plus ou moins 13 points | 58 % et 84 % |
| 100 | plus ou moins 9 points | 62 % et 80 % |
| 350 | plus ou moins 5 points | 66 % et 76 % |
| 1 000 | plus ou moins 3 points | 68 % et 74 % |

Deux reels à 65 % et à 75 % sur 50 vues chacun : on ne peut rien dire.

**Combien de vues pour voir un vrai écart** [Établi : calcul, 5 % de risque de fausse alerte, 80 % de chances de voir l'écart]

| Écart cherché sur le taux de saut | Vues par version | Soit, à 50 vues par reel |
|---|---|---|
| 20 points (71 % contre 51 %) | environ 90 | 2 reels par version |
| 15 points (71 % contre 56 %) | environ 160 | 3 ou 4 reels par version |
| 10 points (71 % contre 61 %) | environ 350 | 7 reels par version |
| 5 points (71 % contre 66 %) | environ 1 350 | 27 reels par version |

Ce sont des minimums. En vrai, chaque reel touche un public différent, donc le bruit est plus grand que dans ce calcul.

**Envois, enregistrements, abonnements : trop rares pour un test reel par reel.** Nous avons eu 7 envois sur environ 6 900 vues (124 reels à 56 vues), soit 1 envoi par 1 000 vues. Un reel à 50 vues affiche donc zéro envoi 19 fois sur 20, même si rien ne cloche. Ces chiffres se lisent regroupés, par format et sur 4 semaines. Repère : sur environ 1 000 vues, on attend 1 envoi au rythme actuel ; 4 envois ou plus sont un vrai progrès, moins que cela ne prouve rien [Établi : calcul].

**Temps moyen regardé.** Comparer la médiane d'au moins 5 reels par version, pas deux reels entre eux.

**Le minimum avant de conclure**
- 100 vues cumulées par version : on peut lire une direction, seulement si l'écart dépasse 20 points.
- Pour conclure : au moins 5 reels et 300 vues cumulées par version, un écart d'au moins 10 points sur le taux de saut ou de 2 s sur le temps regardé, et le même résultat la deuxième semaine.
- Sinon, la leçon écrite est « pas de conclusion », et on passe à un écart plus gros à tester.

Conséquence : on teste d'abord des différences franches (une bague qui brille contre une carte de texte), pas des détails (deux polices).

## 6. Rapport de la semaine (10 minutes, le dimanche)

| Chiffre | Cette semaine | Semaine d'avant | Barre « garder » | Où le lire |
|---|---|---|---|---|
| Reels publiés | | | 4 à 5 | `social_reels` |
| Vues médianes à 72 h | | | 150 | `social_reels` |
| Taux de saut médian | | | 60 % ou moins | `social_reels.metrics` |
| Temps moyen regardé, médian | | | 5 s, ou 40 % du reel | `social_reels.metrics` |
| Envois divisés par la portée, 4 dernières semaines | | | 0,5 % | `social_reels.metrics` |
| Enregistrements | | | à suivre | `social_reels.metrics` |
| Abonnements par 1 000 vues | | | 1 | `social_reels.metrics` |
| Visites du profil | | | à suivre | Instagram Insights |
| Messages privés reçus | | | à suivre | Boîte Instagram |
| Messages avec photo, ou réservations venues d'Instagram | | | 2 en 30 jours | `clients` |
| Consultations venues de la vidéo | | | à suivre | `clients` |
| Dépôts venus de la vidéo | | | à suivre | `payments`, `clients` |
| Revenu attribué à la vidéo | | | à suivre | `v_canaux` |
| TikTok : vidéos, vues médianes, temps moyen | | | à suivre | TikTok Analytics |

Puis quatre lignes :
- **Test en cours** : variable, versions, vues cumulées par version, verdict (garder, modifier, abandonner, pas de conclusion).
- **Meilleur reel et sa leçon.**
- **Pire reel et sa leçon.**
- **Une décision pour la semaine prochaine.** Une seule.

« À suivre » veut dire : pas encore de barre. On note le chiffre quatre semaines, puis on fixe la barre sur notre propre médiane.

## 7. Seuils qui déclenchent une décision

| Quand | Seuil | Décision |
|---|---|---|
| 72 h après un reel d'essai | Partagé aux abonnés par Instagram ; ou 1 abonnement ou 1 envoi ; ou taux de saut sous 65 % et au moins 5 s regardées | Garder : 3 à 5 variantes, une seule chose changée à la fois |
| 72 h | Une seule des deux moitiés passe (saut ou temps) | Modifier : voir le diagnostic |
| 72 h | Rien ne passe | Retirer (statut `retired`) |
| En tout temps | 600 vues ou plus | Gagnant : courriel à Rayane pour le passer sur la page réelle ; signalé « douteux » si le taux de saut dépasse 80 % |
| Deux échecs de suite | Même format | Arrêt du format pendant 2 semaines |
| Chaque dimanche | La médiane des 2 dernières semaines bat la barre | La barre monte. Elle ne baisse jamais. |
| Répétition | Les mêmes plans reviennent d'un reel à l'autre | Pause du montage jusqu'aux nouveaux plans |
| 30 jours | Moins de 2 messages avec photo ou réservations venus d'Instagram | Changer l'offre et l'appel à l'action, pas le montage [Hypothèse à tester] |
| 60 jours | Aucune consultation venue de la vidéo | Rayane décide : continuer, ou déplacer du temps vers un autre canal |

Les sept premières lignes sont des règles déjà en vigueur. Les deux dernières sont des recommandations : elles s'appliquent si Rayane les accepte.
