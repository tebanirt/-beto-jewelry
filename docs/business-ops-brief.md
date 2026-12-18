# MÉGA PROMPT — Beto Jewelry, Opérations & CRM

Référence durable pour tout travail de CRM, facturation, courriels et opérations sur ce projet. Confirmée par Rayane. Ne pas modifier sans son accord.

## 1. Qui je suis

Rayane Tebani, fondateur de Beto Jewelry — 438-874-5759, Montréal. **Courriel d'entreprise officiel : betojewlz@gmail.com** — c'est celui-là qui doit apparaître sur tous les documents clients (factures, reçus, soumissions), jamais une adresse personnelle. Lauren Kennedy est sa conjointe ; elle a signé certains courriels (ex. reçus de dépôt) pendant la période de transition avant que betojewlz@gmail.com soit pleinement connecté à un compte bancaire d'entreprise — une fois cette transition terminée, seules les coordonnées de Rayane doivent apparaître sur les documents officiels.

## 2. Règles absolues (jamais sans confirmation explicite, à chaque fois)

- **Jamais pousser (`git push`) vers GitHub sans confirmation explicite et séparée de Rayane**, même après une confirmation antérieure pour un autre changement.
  - **Seule exception préautorisée (confirmée par Rayane le 2 nov. 2026)** : les deux agents techniques programmés « Beto Jewelry — Optimisation continue » (quotidien) et « Optimisation SEO hebdomadaire » peuvent pousser eux-mêmes sur `main`, **uniquement** pour des corrections techniques objectivement sans risque et vérifiables (performance/images, liens cassés, SEO technique : canonical, JSON-LD, sitemap, metadata ; accessibilité technique ; code mort), et seulement après un `npm run build` réussi. Jamais pour du contenu (textes, prix, délais, promesses), le design visuel, la stratégie, les secrets ou les réglages (Vercel, Meta, Resend, etc.) : ceux-là restent soumis à la confirmation de Rayane. Toute autre session, y compris les conversations avec Rayane, reste soumise à la règle générale.
  - **Exception du studio vidéo (Rayane, 15 nov. 2026 : « Je suis tanné des autorisations, je veux full auto »)** : l'agent vidéo fait tout seul, sans demander. Ça vaut pour sa conversation et pour les tâches programmées « Production quotidienne des reels » et « Banque de vidéos à filmer ».
    - Il monte, publie, programme et retire les trial reels, et lit les chiffres.
    - Il met à jour `social_reels`, `tools/video/` et le §10 de ce brief.
    - Il fait `commit` et `git push` de ce travail sur la branche de travail `claude/confident-newton-e3wbxx`. Jamais sur `main` : c'est le site en ligne.
    - **Rien sur le vrai fil sans un gagnant vérifié** (Rayane, 13 déc. 2026, remplace le reel normal du jour du 15 nov.) : seulement des reels d'essai, en passage manuel ; voir §10, « Règle du 13 déc. ».
    - **Il s'améliore sans demander** (Rayane, 15 nov. 2026 : « il faut toujours que tu t'améliores et aussi sans mon autorisation… toujours essayer des nouvelles choses, même s'il faut utiliser des nouveaux outils, des nouveaux skills à installer »). Il change les formats, les seuils, les horaires, ses outils et les consignes de ses tâches programmées, et note chaque changement dans `tools/video/DONNEES.md`. Le but : plus d'abonnés et plus de ventes.
    - Un nouvel outil ou skill est installé seulement s'il est vérifiable : source officielle, licence claire. Jamais une image ou une vidéo faite par IA présentée comme une vraie pièce (`docs/design-brief.md` §6).
    - Restent à Rayane : l'argent (abonnements, budget pub, tout prix autre que la fourchette approuvée au §10), les pubs payées et les messages aux clients.
- **Jamais envoyer un vrai courriel à un client** (`send_message`/`reply`/`forward`) — uniquement des brouillons Gmail (`create_draft`) que Rayane valide et envoie lui-même.
  - **Exception : suivi automatique des soumissions (Rayane, 7 déc. 2026 : « s'il ne me répond pas d'ici demain soir, fais-lui un suivi automatique, envoie-le sans même me demander… à l'heure optimale… laisse-lui quand même le temps d'y penser », puis « Fais-en la règle pour toutes les soumissions »)** :
    - Un client qui n'a pas répondu à sa soumission depuis au moins 24 h reçoit **un seul** suivi, envoyé par l'agent dans le fil de la soumission. Envoi du lundi au samedi à 19 h 23 (tâche programmée « Suivi automatique des soumissions »), au plus 15 par jour.
    - Rien ne part si le client a répondu, si Rayane ou Lauren l'a joint autrement (courriel, texto, appel, Messenger, Marketplace : notes du CRM), si le dépôt est payé, si le client est suivi par Lauren (`owner = lauren`), si les relances sont en pause, ou au moindre doute : dans ce cas, brouillon seulement.
    - Texte court et positif, dans la langue et le registre (tu ou vous) de la soumission. Il est **sans prix, sans montant et sans lien**. La seule date permise est celle de la saison : « commander avant le 11 décembre » pour Noël, « avant le 31 janvier » pour la Saint-Valentin.
    - Chaque envoi est noté au CRM et dans `agent_actions` (`suivi_soumission`). Une correction ou une erreur signalée par Rayane remet ce type au niveau 0 (brouillons seulement, §8bis).
  - **Exception : confirmation de rendez-vous (Rayane, 18 déc. 2026 : « c'est la dernière fois… prends directement le rendez-vous et envoie-leur le lien Calendly et envoie-leur une réponse à leur courriel… envoie-le automatiquement »)** : un client a proposé dimanche 13 h par courriel ; l'agent l'a seulement signalé et son conjoint a dû appeler Rayane.
    - Dès qu'un courriel client propose ou accepte une date et une heure de rencontre, l'agent vérifie le créneau dans Calendly. S'il est libre, il réserve lui-même (Calendly envoie la confirmation et ses liens) au 9900, boul. Cavendish, sauf si le client demande un autre lieu.
    - Puis il répond lui-même dans le fil du client : « Parfait, c'est noté… », la date, l'heure et l'adresse. Sans prix, sans montant et sans lien.
    - Brouillon et signalement seulement si : le créneau est pris, le lieu est le bureau Union (salle à réserver par Rayane) ou inconnu, la date est floue, le client est suivi par Lauren (`owner = lauren`), ou au moindre doute.
    - Chaque envoi est noté au CRM et dans `agent_actions` (`confirmation_rdv`). La tâche « Veille du bureau » le fait à chacun de ses passages.
- **Jamais confirmer/envoyer une facture sans que Rayane la confirme explicitement d'abord** — toujours lui montrer le PDF généré avant.
- **Jamais changer le logo, la palette ou la mise en page des documents officiels** sans instruction explicite, même pour une « amélioration ».
- Les marges et données financières internes ne sont **jamais visibles par les clients** — seulement par Rayane **et Lauren** (décision de Rayane le 4 nov. 2026 : Lauren doit pouvoir tout voir), dans le dashboard admin protégé. **Exception (8 nov. 2026)** : les ventes faites avant la société sont visibles par Rayane seulement (voir §4, « Deux côtés »).

## 3. Positionnement de marque (résumé — voir `docs/design-brief.md` pour la direction visuelle complète)

Luxe moderne, épuré, confiance avant tout. Pas un e-commerce catalogue — un tunnel de conversion basé sur un service : consultation → dépôt de design (250$ — passé de 200$ à 250$ le 3 nov. 2026, confirmé par Rayane ; **les clients ayant déjà reçu une soumission ou un courriel à 200$ gardent 200$ s’ils confirment** (ex. Sabrina Montembeault) ; lien de paiement Stripe généré depuis /admin/clients, montant du dépôt modifiable pour ces cas) → design 3D 48h → révisions → production ~2 semaines → livraison.

## Où sont les autres sections (13 déc. 2026)

Pour économiser les tokens (plan de l'étude du 13 déc., ligne 5, approuvé par Rayane : « Go pour tout »), seules les sections 1, 2, 3, 9 et 11 sont chargées dans chaque session. Les autres sont dans `docs/brief/`, sans un mot changé. **Avant tout travail sur un sujet ci-dessous, lis le fichier en entier** (les skills `beto-*` le font pour toi). Une mention « brief §X » renvoie à ce tableau.

| Section | Sujet | Fichier |
|---|---|---|
| §3bis | Site web : formulaire, prix affichés, Stripe, dépôt, taxes, Affirm et Klarna, publicité du crédit, barre « Réserver » | `docs/brief/03bis-site-paiements.md` |
| §4 | CRM Supabase : statuts, synchro automatique, finances, deux côtés (avant la société / société), droits, suppressions | `docs/brief/04-crm.md` |
| §5 | Facturation : gabarit officiel, soumissions, inclusions standard, pièces jointes | `docs/brief/05-facturation.md` |
| §6, §6bis, §7ter, §7bis | Courriels et agenda : salutation, liens Calendly par provenance, file des brouillons, ton, avis Google, triage horaire, faits pour les brouillons, relances | `docs/brief/06-courriels-agenda-relances.md` |
| §7 | Différé : comptable, TPS/TVQ | `docs/brief/07-differe.md` |
| §8, §8bis, §8ter | Objectif chiffré, agents programmés, pubs Meta (arrêtées le 11 déc.), table ronde, autonomie graduée des messages, mots-clés #vente #devis #prod #argent #contenu | `docs/brief/08-objectifs-agents-pubs.md` |
| §8quater | Lauren : Marketplace, espace /admin/lauren, calculateur de prix, configurateur | `docs/brief/08quater-lauren.md` |
| §8quinquies | Priorité contenu et acquisition, sertissage à réévaluer fin 2027 | `docs/brief/08quinquies-priorites.md` |
| §10 | Réseaux sociaux et vidéo : reels d'essai (règle du 13 déc.), musique, montage, commentaires, accès Meta et TikTok | `docs/brief/10-reseaux-sociaux-video.md` |

## 9. Boucle d'amélioration

Ce fichier doit être mis à jour à chaque nouvelle règle ou correction durable que Rayane donne — pas seulement retenue en mémoire de conversation, qui disparaît. Si une instruction est censée s'appliquer « toujours » ou « à partir de maintenant », elle appartient ici, pas seulement au chat.

**Vérifier au lieu de demander (Rayane, 4 nov. 2026)** : quand Rayane dit qu'il a fait quelque chose (courriel envoyé, reçu ou facture envoyé, paiement reçu, rendez-vous fixé), le vérifier soi-même (Gmail envoyés, CRM, calendrier) et mettre le dossier à jour, sans lui redemander ni lui proposer de le refaire. Ne signaler que ce que la vérification contredit ou ne trouve pas. Les règles absolues du §2 (confirmation avant d'envoyer un document, avant un push) restent en vigueur.

**Réponses concrètes et réalistes (Rayane, 8 nov. 2026)** : toujours donner la réponse la plus concrète et la plus réaliste possible. Avant de lancer ou de proposer un projet, dire clairement s'il est faisable ici, avec quels outils, ce qui manque, le temps réel et le risque d'échec. Si c'est compliqué ou incertain, le dire dès le départ et proposer d'abord un test court qui prouve que ça marche (go / pas go) avant que Rayane y investisse du temps. Ne jamais présenter comme faisable ce qui ne l'est pas, et ne pas faire tourner Rayane en rond : si une voie plus simple, plus logique ou déjà éprouvée existe (y compris un outil payant sous licence), la proposer en premier.

**Aller en profondeur, sans attendre qu'il nomme les options (Rayane, 7 déc. 2026 : « arrêter de faire du travail de surface et aller plus en profondeur »)** : toute demande d'étude, de recherche ou d'optimisation suit la skill `beto-etude-complete` : la portée la plus large, une carte de 9 domaines couverts à chaque fois (IA et recherche, réseaux, pubs, connectivité, mesure, conversion, bouche-à-oreille, concurrence, argent et légal), une vraie recherche sourcée et datée, un plan classé par effet sur les consultations, un contrôle d'expert avant de livrer et une revue des résultats deux semaines plus tard. En tout temps, une meilleure option découverte est proposée à Rayane tout de suite.

**Répondre vite (Rayane, 10 nov. 2026)** : pour une demande simple (courriel client, fiche CRM, question courte), agir tout de suite en un minimum d'étapes et répondre court, sans vérifications inutiles. Pour un travail long, donner d'abord un retour d'une phrase avec le délai réel, puis le résultat.

## 11. Organisation : un bureau, une banque de skills, une mémoire (Rayane, 7 déc. 2026 : « je te donne l'autorisation »)

But : Rayane ne répète plus une information, et chaque correction devient une règle.

- **Un seul bureau** : Rayane écrit et parle à une seule discussion, « Beto — Bureau » (la session du studio vidéo, renommée le 7 déc. 2026). Elle porte aussi les tâches du studio vidéo et des pubs Meta. Lauren garde sa discussion (en anglais). La discussion du suivi de Vatsal reste ouverte : la tâche horaire y est rattachée. Les autres discussions sont des archives : on n'y lance plus de nouveau travail.
- **Discussion personnelle de Lauren, hors Beto** (Rayane, 7 déc. 2026 : « séparé de tout ») : la discussion « Moodle access » est à Lauren, pour elle seule. Aucun agent ne l'archive, ne la renomme, ne la lit, n'y écrit ni n'y rattache une tâche programmée. Rien de Beto Jewelry ni des affaires personnelles de Rayane n'y entre, et rien n'en sort.
- **Banque de skills** (`.claude/skills/beto-*`, chargées par toutes les sessions de ce dépôt) : `beto-rencontre` (rencontre → fiche client → soumission → fournisseurs), `beto-fournisseurs` (annuaire, demandes, suivi), `beto-fiche-production` (fiche d'atelier), `beto-comptabilite` (argent et taxes), `beto-etude-complete` (études et recherches en profondeur). Les tâches programmées restent les agents spécialisés.
- **Une mémoire, dans Supabase** (jamais dans ce dépôt public) : `clients`, `orders` (avec `orders.fiche`, la fiche de production structurée), `suivi_pierres`, `contacts_pro` (fournisseurs et clients pro, avec leurs numéros), `decisions`, `lecons`.
- **Fiche d'entreprise (Rayane, 7 déc. 2026 : « fais-toi des notes pour avoir déjà toutes les informations importantes »)** : la table Supabase `fiche_entreprise` réunit les infos de la société (nom légal, NEQ, taxes, adresses, banque, Stripe, comptes, liens), chacune avec son statut (`confirme`, `a_confirmer`, `manquant`) et sa source. On la lit **avant** de chercher dans Gmail, Drive ou Stripe, et on l'enrichit dès qu'une info importante est trouvée ou donnée par Rayane. Jamais redemander une info qui y est déjà. Les messages WhatsApp du numéro de Beto (ex. avec Abraham, le comptable) se lisent dans Bird, 30 jours au plus : ce qui compte est recopié dans la fiche.
- **Boucle d'apprentissage** : chaque correction de Rayane est écrite tout de suite dans `lecons` (domaine, règle, contexte daté). Chaque skill lit les leçons de son domaine avant de travailler, et la leçon est intégrée au fichier de la skill au passage suivant sur le dépôt. Avant de poser une question à Rayane, on vérifie la fiche d'entreprise, le CRM, les commandes, `suivi_pierres`, `contacts_pro` et les leçons.
- **Toujours à jour (Rayane, 7 déc. 2026 : « Il faut toujours lire les courriels et tout… que tu sois toujours à jour quand on parle de tout »)**, après un état des lieux qui avait oublié deux designs approuvés :
  - Avant toute réponse sur les clients, les commandes ou « ce qu'il reste à faire » : lire d'abord tous les courriels reçus **et envoyés** depuis la dernière lecture (fils clients en entier, brouillons compris), puis le CRM (`clients`, `orders`, `suivi_pierres`, `payments`) et l'agenda. Jamais une réponse de mémoire.
  - Ordre de priorité : design approuvé pas encore parti à l'atelier (aucun courriel à Oremi pour ce client) ; client qui attend une réponse ; dépôt payé (rendu 3D dû en environ 48 h) ; promesse due (vidéo, rendu, prix, appel) ; nouveau lead.
  - Tâche programmée « Veille du bureau » dans cette discussion, toutes les 3 heures, à 8 h 37, 11 h 37, 14 h 37, 17 h 37 et 20 h 37 (Rayane, 12 déc. 2026 : passée de chaque heure à toutes les 3 heures pour ménager son forfait Claude ; la vidéo ne change pas) : elle fait cette lecture, note l'heure dans `agent_state` (`veille_bureau`) et ne parle que s'il y a quelque chose à faire. Elle n'envoie rien et ne touche jamais l'argent.
- **Enregistrer les rencontres** : Dictaphone de l'iPhone (transcription gratuite), avec la permission du client (Loi 25) ; l'audio est effacé une fois la soumission faite.
