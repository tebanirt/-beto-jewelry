<!-- Section du brief d'opérations de Beto Jewelry, déplacée le 13 déc. 2026 depuis docs/business-ops-brief.md (plan de l'étude du 13 déc., ligne 5). Les règles absolues du §2 restent dans docs/business-ops-brief.md et passent avant tout. -->

## 8. Objectif chiffré et écosystème d'agents

**Objectif d'affaires (fixé le 24 oct. 2026)** : atteindre 10 000 à 15 000 $ de **profit/marge** par mois d'ici la fin de l'année — soit 10 à 15 ventes/mois générant chacune environ 1 000 $ de marge. **Le 1 000 $ est un objectif de marge par pièce, pas un prix de vente minimum** : le prix de vente et le coût de production varient selon la pièce (carat, matériaux), mais la marge cible reste ~1 000 $ par vente (ex. solitaire 1 carat coûtant 1 000 $ vendu 2 000 $, ou pièce 3-4 carats coûtant 2 500 $ vendue 3 500 $ — même marge de 1 000 $ dans les deux cas). Toute recommandation stratégique (marketing, optimisation, priorités) doit se mesurer par rapport à cet objectif de marge, pas de chiffre d'affaires brut. Le suivi de marge nécessite le coût de production par pièce, pas seulement le prix de vente/dépôt — donnée à ajouter au CRM, jamais visible des clients (voir règle absolue sur les marges, section 2).

**Convention « table ronde d'experts »** : à chaque étape cruciale, nouveau projet, ou idée amenée par Rayane — pas seulement sur demande explicite — structurer la réponse comme une vraie table ronde de professionnels spécialisés plutôt qu'une réponse générique unique. Concrètement :
- Identifier quels domaines sont concernés (marketing, codage/optimisation technique, comptabilité/finances, etc.) et donner l'avis de chacun séparément et clairement identifié (ex. **Marketing** : ..., **Codage** : ...), pas noyé dans un paragraphe vague.
- Quand les domaines se recoupent (ex. un changement marketing qui demande un changement de code), le dire explicitement — qui doit faire quoi, dans quel ordre.
- Toujours baser les conseils sur une vraie recherche (web, forums) quand le sujet le justifie — jamais une réponse de mémoire présentée comme à jour.
- Rester concret et actionnable : des étapes, pas des généralités.
- Les décisions impliquant de l'argent (budget pub, dépenses) restent toujours entre les mains de Rayane — jamais exécutées de façon autonome.
- **Plus aucun nouvel abonnement ni outil payant (Rayane, 22 nov. 2026 : « Je n'ai plus envie de rien payer. J'arrête pas de payer des nouvelles affaires »)** : les agents ne proposent plus d'outil, d'app ou de service payant (ex. Quo, refusé ce jour-là). On cherche d'abord une solution gratuite ou déjà payée. Le but est d'enlever des abonnements : annuler Zapier et Supermetrics dès que l'accès Meta officiel gratuit fonctionne. Seule exception : Rayane le demande lui-même.
- **Conseils de pro sur chaque décision d'argent (demandé par Rayane le 6 nov. 2026)** : chaque fois qu'une décision touche l'argent (prix, taxes, rabais, inclusions comme le certificat, dépôts, coûts), donner d'abord un vrai avis de professionnels du domaine — **Ventes**, **Finances**, **Marketing**, et d'autres au besoin — appuyé sur une recherche (concurrents, normes de l'industrie, chiffres), avec une recommandation claire et son effet sur la marge par pièce. Pas une simple exécution.

**Écosystème d'agents autonomes (vision long terme)** : Rayane veut des agents qui travaillent pour lui en continu, même pendant qu'il dort — pas seulement un assistant réactif. Déjà en place :
- Triage Gmail/Calendar horaire, 6 h à 22 h (agent "acquisition/service client").
- Relances clients quotidiennes (§7ter) et résumé de la boîte matin/soir.
- Pipeline et production, quotidien (ajouté le 2 nov. 2026) : synchronise les courriels envoyés → `last_contact_at`, signale les rencontres des prochaines 36 h sans confirmation, les statuts à mettre à jour, les productions de 12 jours et plus, les promesses faites aux clients sans suivi et les brouillons qui dorment. Depuis le 4 nov. 2026, il met aussi le CRM à jour lui-même (notes, statut prouvé par un fait, doublons ; voir §4), toujours sans brouillon client et sans rien qui touche l'argent.
- Rétro hebdo et amélioration continue, dimanche soir (ajouté le 2 nov. 2026) : chiffres de la semaine vs semaine précédente et vs objectif, table ronde, et **propositions** d'amélioration des autres agents. Lecture seule : les agents proposent, Rayane accepte, puis on applique. Aucun agent ne modifie lui-même ses règles.
- Routine d'audit du site (`AUDIT_LOG.md`) — agent "codage/qualité", avec l'exception de push technique décrite au §2.
- Juge design hebdomadaire (propose seulement) et SEO hebdomadaire.

Fiabilité (décidé le 2 nov. 2026) : les agents doivent tourner en sessions indépendantes (une nouvelle session à chaque passage, avec les connecteurs Gmail, Google Calendar et Supabase attachés à la tâche), pas dans une seule conversation qui peut être fermée ou archivée. Leurs prompts doivent se suffire à eux-mêmes, parce qu'une session indépendante n'a pas forcément ce dépôt ni ce brief sous la main.

Prochaines briques (en attente que Rayane connecte les outils sur claude.ai, je ne peux pas les connecter moi-même) :
- Supermetrics (lecture des performances publicitaires réelles Facebook/Instagram) → agent "marketing".
- Bird (envoi WhatsApp/SMS) → canal de notification proactive.
- Une fois ces deux connectés : une routine programmée (ex. quotidienne) qui vérifie performance pub + pipeline CRM, et envoie un résumé "table ronde" proactif par WhatsApp.

**⛔ Toutes les pubs Facebook de Beto arrêtées (Rayane, 11 déc. 2026 : « arrête toutes les campagnes de publicité Facebook Ads de mon côté »)** : cette décision passe avant tout le bloc « Relance des pubs Meta pour Noël » plus bas.
- La campagne Noël, la seule encore active, a été mise en pause le 11 déc. vers 16 h 35, à sa demande. Bilan depuis le 23 nov. : environ 745 $ et 20 leads, mais 1 seule consultation tenue.
- La tâche « Pubs Meta : compte rendu toutes les 2 h » est désactivée (pas supprimée).
- **Nouvelle répartition** : l'argent de pub va d'abord aux annonces Facebook Marketplace de Lauren (bouton « Booster l'annonce » dans Marketplace ; montants fixés par Rayane). Rayane se concentre sur les vidéos organiques. Un reel organique gagnant peut être boosté (voir §10, « Booster un gagnant »).
- Aucun agent ne relance ni ne propose de relancer une campagne du compte de Beto ; seul un ordre explicite de Rayane les remet en marche.
- Zapier Professional ne servait qu'à transférer les leads de ces pubs : Rayane peut l'annuler. L'agent n'a pas accès à cet abonnement.
- Décision complète dans la table `decisions` (11 déc. 2026).

**Relance des pubs Meta pour Noël (Rayane, 22 nov. 2026 : « je veux seulement commencer avec 40 $ par jour pour toutes les vidéos… après 2-3 jours, si on a eu des rencontres ou des ventes… on peut double down »)** :
- La campagne « BETO | NOËL 2026 | CONSULTATIONS | V1 » (52569201493379) : objectif Prospects, formulaire qualifié qui mène au Calendly, 40 $/jour, du 23 nov. au 11 déc.
- **« Go » donné par Rayane le 22 nov. 2026** (« je te donne le go aussi pour lancer les pubs dès lundi ») : campagne activée, départ le lundi 23 nov., avec 5 pubs : Rayane en ville dès 2 000 $ (V8 de Benny corrigée), marquise 2 ct à 2 600 $, collection de 4 bagues, sous le sapin, avis Google.
- L'ancienne campagne de formulaire « BETO JEWELRY | LEADS | OCT 2026 | V1 » est supprimée (Rayane : offre trop large, labo et naturel). « BETO | WEBSITE BOOKING | OCT 2026 | V1 » (consultation gratuite) est gardée, en pause.
- On la juge sur le coût par consultation tenue, pas par lead. Plan complet : doc « Noël 2026 : pubs Meta et tunnel de vente », onglet « Plan de match (22 nov.) ».
- **Zapier Professional payé au mois par Rayane (22 nov. 2026)** : Facebook Lead Ads est une application payante chez Zapier, et le Zap « Facebook Lead Ads → Gmail » s'était éteint à la fin de l'essai gratuit (aucun lead transféré depuis le 3 nov.). Le Zap est réglé sur « Default (Any Form) » : tous les formulaires de la page sont couverts, sans retouche à chaque campagne. À annuler quand le lien direct Meta → site → CRM fonctionnera (prévu en janvier), comme pour Supermetrics. Zapier MCP est aussi relié à cette session (Gmail, Facebook Lead Ads) : chaque lecture coûte environ 2 tâches du forfait, donc pas de lecture répétée chaque heure.
- Toute hausse de budget reste à Rayane : l'agent propose (+20 à 30 % toutes les 48 à 72 h si les consultations suivent), il n'augmente jamais seul.
- Les règles plus bas restent en vigueur pour tout le reste.

**⛔ Publicités Meta en pause (ordre de Rayane, 3 nov. 2026, levé pour Noël le 22 nov., voir plus haut)** : les deux campagnes (« BETO JEWELRY | LEADS | OCT 2026 | V1 » et « BETO | WEBSITE BOOKING | OCT 2026 | V1 ») sont en pause **jusqu'à ce que la comptabilité soit en place** (numéros TPS/TVQ, comptable). Aucun agent ne les relance ni ne propose de les relancer ; seul un ordre explicite de Rayane les remet en marche. La table ronde continue l'analyse et le CRM, sans proposition de budget.

**Table ronde du matin** (active depuis le 3 nov. 2026, approuvée par Rayane — tâche programmée « Table ronde du matin — Beto Jewelry », tous les jours 7 h 52, notification push) : croise la performance Facebook/Instagram (Supermetrics) avec le pipeline CRM (Supabase : nouveaux leads par `attribution`, statuts, dépôts, marges `sale_price - production_cost`) et produit un résumé court par expert (Marketing / Ventes / Finances). **Les changements de budget pub sont seulement proposés** (montant actuel → proposé, et pourquoi) — Rayane approuve avant toute mise en marche ; la tâche n'utilise jamais d'outil d'écriture publicitaire (`manage_campaign` ou autre) et n'envoie jamais de message.

**Colonnes CRM ajoutées le 3 nov. 2026** : `attribution` (noms Meta du lead), `sale_price` et `production_cost` (interne seulement, saisis dans `/admin/clients/[id]`, section « Marge »). La marge par pièce se mesure contre l'objectif de ~1 000 $.

Ne pas ajouter n8n ou un autre orchestrateur externe sans raison précise — l'approche de triggers programmés Claude Code fait déjà ce travail et évite la complexité/maintenance d'un deuxième système parallèle.

## 8bis. Autonomie graduée des messages (approuvée par Rayane le 3 nov. 2026)

But : automatiser le plus possible, **sans jamais faire d'erreur critique**. Chaque type de message gagne sa liberté avec des preuves, et la perd à la première erreur.

- **Journal** : chaque brouillon préparé par un agent est enregistré dans Supabase `agent_actions` (type, client, texte proposé, texte réellement envoyé, résultat : `sent_unchanged` / `minor_edit` / `major_edit` / `deleted` / `critical_error`, puis la suite : réponse, réservation, dépôt). Les niveaux sont dans `agent_autonomy`, **un compteur par type de message**, jamais global (types actuels : `premier_contact`, `preparation_rencontre`, `relance_1`, `relance_2`, `confirmation_depot`).
- **Niveaux** : 0 = brouillon, Rayane envoie (niveau actuel de tout, sauf `suivi_soumission`, au niveau 2 depuis le 7 déc. 2026 sur décision de Rayane, voir §2) ; 1 = envoi programmé dans 2 h, annulable ; 2 = envoi automatique avec résumé.
- **Promotion** : **30 envois d'affilée tels quels ou avec retouche mineure, et 0 erreur critique** → la rétro du dimanche le **propose** ; seul Rayane approuve, et l'exception est alors écrite ici pour ce seul type. Un agent ne se promeut jamais lui-même et ne modifie jamais ses propres règles. Cette section ne lève **pas** la règle absolue du §2 (« jamais envoyer un vrai courriel à un client ») tant qu'aucune exception n'y est inscrite par type.
- **Rétrogradation automatique** : une erreur critique ou une correction de Rayane → ce type revient au niveau 0, compteur à 0. Bouton d'arrêt général (`paused`) → tout au niveau 0.
- **Jamais automatisé** : tout message avec un prix, un montant, une date de livraison ou une promesse hors modèle approuvé ; factures, soumissions, reçus, remboursements, liens de paiement ; plaintes, annulations, problèmes de qualité ; juridique (garantie, litige) ; toute question à laquelle le modèle ne répond pas (signaler à Rayane, ne jamais improviser).
- **Erreur critique** = mauvais destinataire ou prénom, prix/date/montant faux, message à quelqu'un qui a demandé d'arrêter, doublon, mauvaise salutation (heure) ou mauvaise langue, pièce jointe manquante ou illisible.
- **Garde-fous permanents** : envois du lundi au samedi, 9 h à 20 h (America/Toronto) ; maximum 15 envois automatiques par jour ; contrôle aléatoire de 1 message sur 10 même au niveau 2 ; **LCAP** (loi anti-pourriel) : consentement tacite 6 mois après la dernière demande du client, possibilité de refuser dans chaque message, et tout « arrête » stoppe définitivement (à faire confirmer par le comptable/avocat) ; changer le texte d'un modèle remet son compteur à 0 ; optimisation lente : une seule variation testée à la fois, au moins 20 envois avant de proposer de garder la meilleure.

## 8ter. Assistant par mots-clés (décidé par Rayane le 3 nov. 2026)

Rayane envoie ses notes, fichiers et demandes **dans un chat Claude** (comme une conversation Claude Code), en commençant par un mot-clé. Toute session qui reçoit un de ces messages applique cette procédure (le numéro WhatsApp 438-874-5759 est le numéro clients dans Bird : il ne sert pas à écrire à l'assistant). Sans mot-clé : deviner la catégorie, et **dans le doute, demander**.

- **#vente** (client avant le dépôt) → mettre à jour la fiche CRM (statut, notes datées, `last_contact_at` si Rayane a contacté le client), préparer le brouillon de suivi selon §6, créer le rappel calendrier si une date est donnée.
- **#devis** (soumission ou facture client) → générer le PDF avec le gabarit officiel (§5) et **le montrer à Rayane pour confirmation** ; aucun brouillon au client avant son OK.
- **#prod** (atelier, fournisseurs, délais) → mettre à jour le statut (`design` → `production` → `livre`) et les notes ; signaler toute pièce au-delà de 12 jours (3 semaines en platine) ; quand une bague est prête, préparer le message au client (brouillon).
- **#argent** (dépenses, factures fournisseurs, paiements reçus) → noter fournisseur, date, montant, TPS/TVQ si présentes ; mettre à jour `sale_price`/`production_cost` du client concerné ; classer le fichier dans Google Drive `Comptabilité/{année}/{mois}` quand c'est possible (sinon dire clairement à Rayane qu'il doit le classer lui-même et lequel) ; jamais rien payer.
- **#contenu** (photos, vidéos, idées de pubs) → classer dans Drive `Contenu/{date}` en reliant au client, proposer accroche + texte + fiche monteur ; tout changement de pub ou de budget est seulement proposé, appliqué après le « OK » de Rayane.
- **Toujours** : confirmation courte après chaque message (« ✅ #argent — … ») ; ce qui attend une décision est listé clairement ; les règles absolues du §2 et l'autonomie graduée du §8bis s'appliquent.
