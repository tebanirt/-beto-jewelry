# 12. Audit de l'existant et feuille de route

Écrit le 20 déc. 2026. Audit en lecture seule : aucun fichier existant modifié, rien de publié, aucune écriture dans la base.

**En bref :** presque tout existe déjà. Il manque surtout un statut pour les idées avant le montage, une fiche par vidéo et un rapport hebdomadaire à format fixe. On ajoute peu, on réutilise beaucoup.

## Sur quoi repose cet audit

- **Version lue du studio vidéo :** la branche distante `origin/claude/confident-newton-e3wbxx`, plus récente que la branche ouverte ici (70 fichiers de `tools/video/` diffèrent). Elle a été lue sans rien changer.
- **Vérifié :** la liste des fichiers de `tools/video/` sur les deux branches, le début des nouveaux fichiers, les sections 65 à 72 de `DONNEES.md`, les dossiers sous `src/app/admin` et les colonnes de `social_reels`.
- **Non vérifié :** le contenu complet des fichiers, l'état réel des tâches programmées, la table `banque_plans` (citée par `IDEES_EXPLICATIVES.md`) et le nombre de lignes de `social_reels`. Le chiffre « 124 reels, 56 vues en moyenne » vient de `marketing/reels-sprint/06_REPORT/executive_summary.md`.

## Deux faits à connaître avant tout

1. **Les publications sont en pause depuis le 17 déc. 2026** (décision de Rayane, notée dans `DONNEES.md`). Seuls les chiffres, les commentaires et la banque vidéo continuent. Rien dans ce système ne lève cette pause.
2. **Les règles en vigueur sont dans `tools/video/REGLES_CONTENU.md`** (branche du studio), qui passe avant tout autre réglage : reels d'essai seulement, passage manuel, une variable par semaine.

## a) Ce qui existe et qu'on réutilise

| Composant | Où c'est déjà | Ce qui manque |
|---|---|---|
| Banque d'idées | `tools/video/IDEES_EXPLICATIVES.md` (344 lignes) et `PLAN_CONTENU.md` §3 ; `marketing/reels-sprint/03_CREATIVE/30_reel_concepts.md` ; colonne `social_reels.concept` | Trois listes en texte, sur deux branches, sans statut ni priorité. On ne voit pas ce qui est faisable avec les plans déjà filmés. |
| Chaîne de production | `tools/video/` : `reelkit.py` (moteur), `pro.py` (coupes sur la musique), `pacing.py` (temps de lecture), `pack.py` (formats, couverture, description), `boucle.py` (boucle produit), `explainer.py` (voix off), `editorial.py` et `fluide.py` (montage magazine), `footage_rules.py` (plans interdits), `review.sh` (planche de contrôle) | Le sprint a son propre moteur (`04_EDITING/scripts/render.py`), qui lit un dossier temporaire. Les deux ne se connaissent pas. |
| Banque d'accroches | `marketing/reels-sprint/03_CREATIVE/hook_library.md` ; colonne `social_reels.hook` | Les accroches ne sont pas reliées à leur taux de saut. |
| Listes de plans | `tools/video/LISTE_A_FILMER.md`, `TOURNAGE.md`, `BANQUE.md` ; table `banque_plans` ; `02_ASSETS/footage_inventory.csv` et `best_shots.csv` ; colonne `social_reels.footage` | Pas de liste de plans par vidéo. L'inventaire du sprint couvre 12 clips. |
| Scripts et voix | `03_CREATIVE/voiceover_scripts_fr.md` et `_en.md` ; dossier `tools/video/explainers/` ; voix de synthèse en français et en anglais | La voix de synthèse ne parle jamais au nom de Rayane. Sa vraie voix reste rare : aucun message vocal reçu depuis le 14 déc. |
| Calendrier | `05_PUBLISHING/30_day_content_calendar.md` ; `social_reels.scheduled_at` ; heures fixées dans `REGLES_CONTENU.md` | Le calendrier du sprint n'est pas validé et ne tient pas compte de la pause. |
| Suivi des statuts | `social_reels.status`, `graduation`, `scheduled_at`, `published_at` | Le suivi commence au montage. Rien avant : idée, à tourner, tourné. |
| Tableau de bord | `social_reels.metrics`, `metrics_at`, `views_public`, `likes_public`, `score` ; `meta_direct.py` lit les chiffres | Aucune page d'administration sur le contenu, sur aucune des deux branches. |
| Rapport | Compte rendu quotidien et revue du dimanche dans `DONNEES.md` | Pas de format fixe d'une page. `DONNEES.md` dépasse 1 500 lignes : difficile à relire. |
| Journal de tests | `tools/video/BANQUE_FORMATS.md` (une ligne par format, avec verdict) ; « variable de la semaine » ; `social_reels.hypothesis`, `parent`, `lesson` | Les paires A et B ne sont pas écrites reel par reel. C'est le manque le moins urgent. |
| Faits et règles | `tools/video/FAITS.md`, `REGLES_CONTENU.md` ; brief §10 | Rien : à lire avant chaque texte. |
| Publication et mesure | `meta_direct.py` (accès direct à Meta, depuis le 12 déc.), Supermetrics en parallèle, `tiktok_direct.py` (app en mode d'essai) ; règle des 72 h et règle des 600 vues | Rien à construire. |

## b) Ce qui manque vraiment

1. **Un statut pour les idées** (idée, à tourner, tourné, monté, publié) et un lien entre l'idée et le reel.
2. **Une fiche par vidéo** : brief, script, storyboard, liste de plans. Les gabarits sont dans `templates/`.
3. **Un contrôle qualité écrit en une page.** Il est dans `10_systeme_hebdomadaire.md`.
4. **Un rapport hebdomadaire d'une page** (`templates/rapport_hebdomadaire.md`).
5. **Un seul endroit.** Le sprint est sur une branche, le studio sur une autre.
6. **L'accord des clients, noté.** L'inventaire du sprint signale des clips qui attendent l'accord du client. Il se note dans la fiche du client dans le CRM, jamais dans ce dépôt public.
7. **Le lien avec les ventes.** Le chiffre qui compte est le nombre de consultations venues d'Instagram (brief §8quinquies). Il n'est pas dans le suivi vidéo.
8. **De nouveaux plans et la voix de Rayane.** Aucun outil ne remplace ça.

## c) Feuille de route

### Phase 1 : cette semaine

| Action | Effort | Qui | Risque |
|---|---|---|---|
| Lire `10_systeme_hebdomadaire.md`, choisir le jour fixe de tournage, dire si la pause continue | 15 min | Rayane | Aucun |
| Préparer une vidéo de bout en bout avec les 7 gabarits, sans publier | 1 h, puis le tournage | Assistant, puis Rayane | Gabarits trop lourds : on retire ce qui ne sert pas |
| Demander l'accord écrit des clients pour les clips qui l'attendent, et le noter dans le CRM | 10 min par client | Rayane | Sans accord, le clip ne sort pas |
| Réunir le sprint et le studio sur la branche de travail, et rendre `render.py` indépendant du dossier temporaire | 1 h | Assistant (jamais sur `main`) | Moyen : conflits entre fichiers ; on ne remplace rien sans comparer |
| Ajouter une fiche « À décider » pour la migration proposée | 5 min | Assistant | Aucun |
| Premier rapport hebdomadaire d'une page | 20 min | Assistant | Aucun |

### Phase 2 : dans 30 jours

| Action | Effort | Qui | Risque |
|---|---|---|---|
| Appliquer `proposition_migration_idees_contenu.sql` | 10 min | **Accord de Rayane requis** | Faible : deux tables vides, accès serveur seulement |
| Y verser les trois listes d'idées, sans doublon | 2 h | Assistant | Doublons : on fusionne avant de verser |
| Faire lire la table par « Production quotidienne des reels » et le noter dans `DONNEES.md` | 30 min | Assistant (exception du studio vidéo, brief §2) | Une tâche programmée ne peut rien supprimer : on archive |
| Une variable par semaine, écrite avec son résultat : première image, accroche, durée, vraie voix contre voix de synthèse | Inclus dans la semaine | Assistant et Rayane | Trop peu de vues pour conclure : on refait le test avant de décider |
| Régler la musique sous licence | 15 min | Rayane (abonnement : argent) | Sans licence, pas de chanson connue dans le fichier |

### Phase 3 : dans 90 jours

| Action | Effort | Qui | Risque |
|---|---|---|---|
| Page `/admin/contenu` en lecture seule (idées par statut, reels de la semaine, tests) | 1 à 2 jours | **Maquette d'abord, puis accord de Rayane** | Une page que personne n'ouvre : seulement si le rapport ne suffit pas |
| Ajouter au rapport les consultations venues d'Instagram, lues dans le CRM | 1 h | Assistant, avec l'accord de Rayane sur la consigne de la rétro | Peu de cas : lire la tendance, pas la semaine |
| Publier sur TikTok les gagnants seulement, quand l'app est approuvée | 5 min par vidéo | Rayane ou assistant, selon l'accès | Temps perdu si aucun format ne marche encore sur Instagram |
| Bilan : garder 2 ou 3 formats, arrêter les autres | 2 h | Assistant, décision de Rayane | Garder un format par habitude plutôt que pour ses chiffres |

## d) Ce qu'il ne faut pas construire

- **Pas de deuxième table de reels.** `social_reels` reste la seule source.
- **Pas de troisième moteur de montage.** Il y en a déjà deux à réunir.
- **Pas de nouvel outil d'orchestration** (n8n ou autre) : les tâches programmées suffisent (brief §8).
- **Pas d'outil de calendrier externe** (Notion, Airtable, Later) : un abonnement de plus, et les mêmes données à deux endroits.
- **Pas de tableau de bord avant quatre rapports utiles.**
- **Pas de générateur de scripts à part, ni de storyboard dessiné.** Les gabarits suffisent.
- **Pas de note de prédiction.** Avec quelques dizaines de vues par reel, les données ne le permettent pas.
- **Pas plus de volume.** 124 reels n'ont pas réglé le problème : c'est la première image et l'idée qui comptent.
- **Pas d'image faite par IA présentée comme une vraie pièce** (`docs/design-brief.md` §6).

## Contraintes à respecter

- Le dépôt est public : aucun nom de client, aucun prix autre que la fourchette approuvée.
- Tout changement du site public ou toute nouvelle page d'administration : maquette d'abord, puis accord de Rayane.
- Toute nouvelle table : droits à `service_role` seulement, jamais à `anon` ni à `authenticated`.
- Supabase bloque les suppressions pendant les tâches programmées : on archive, on ne supprime pas.
