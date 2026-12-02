# Envoi automatique des courriels avec lien

Préparé le 2 déc. 2026, pendant l'étude de nuit.

## Le problème réglé

Le connecteur Gmail des agents abîme les liens : il les transforme en redirection Google, et le client voit une page d'avertissement (brief §6). C'est pourquoi tout courriel qui contient un lien passe par la file `gmail_draft_queue`, puis par le programme Apps Script de Rayane, qui en fait un brouillon.

Résultat : un premier contact ou une relance avec le lien Calendly attend toujours que Rayane ouvre Gmail et clique sur « Envoyer », même quand la charte d'autonomie (§2bis) permet de l'envoyer tout de suite.

## La solution

Ce dossier contient un deuxième programme, « Beto — Envoi automatique ». Il ne remplace pas le programme des brouillons.

- Il prend seulement les lignes de la file marquées `mode = 'send'`. Toutes les autres lignes restent des brouillons, comme avant.
- **Garde-fous dans la base, pas dans les agents** (fonction `gmail_queue_claim_send`) :
  - envois du lundi au samedi, de 9 h à 20 h, heure de Montréal ;
  - 15 envois par jour au maximum ;
  - Lauren toujours en copie cachée (son adresse est dans `app_secrets`, jamais dans ce dépôt public).
- **Repli sûr** : une ligne `send` qui ne peut pas partir redevient un brouillon que Rayane relit. C'est le cas hors des heures permises, si le programme n'est pas installé (après 20 minutes) ou si l'envoi échoue.
- Le message part en texte brut. Les liens restent intacts, et le message s'ajoute au même fil que la conversation avec le client.

## Installation (Rayane, environ 5 minutes, une seule fois)

1. Sur script.google.com, connecté à **betojewlz@gmail.com** : « Nouveau projet ». Nomme-le « Beto — Envoi automatique ».
2. Colle le contenu de `Code.gs` à la place du code vide.
3. À gauche, « Services », puis « + », puis « Gmail API », puis « Ajouter ».
4. Dans les paramètres du projet (la roue dentée), sous « Propriétés du script », ajoute ces 3 propriétés. Copie les **mêmes valeurs** que dans ton programme actuel des brouillons (« Projet sans titre ») :
   - `SUPABASE_URL` : l'adresse du projet Supabase ;
   - `SUPABASE_KEY` : la clé publique ;
   - `QUEUE_SECRET` : le code secret de la file.
5. En haut, choisis la fonction `installer`, clique sur « Exécuter » et autorise l'accès à Gmail.

Ensuite, dis-le-moi dans le chat. J'envoie un courriel test à betojewlz@gmail.com pour vérifier que le lien arrive intact.

## Pour les agents et les conversations

- Pour qu'un courriel parte tout seul : `INSERT` dans `gmail_draft_queue` avec `mode = 'send'`, comme pour un brouillon. Les autres colonnes ne changent pas : `to_email`, `subject`, `body_text`, `reply_to_message_id` (l'id d'un **message**, jamais le threadId), `client_id`, `created_by` et, au besoin, `replaces_draft_id`.
- À utiliser seulement pour ce que la charte permet d'envoyer seul (§2bis) : confirmations, préparation de rencontre, relances, réponses déjà couvertes par le brief, demandes d'avis Google.
- Jamais pour un prix, un montant, une soumission, une facture, un reçu, un remboursement, une nouvelle date de livraison, une plainte ou une question juridique. Ces messages restent `mode = 'draft'`.
- La salutation (Bonjour ou Bonsoir) dépend de l'heure d'insertion. Une ligne `send` qui ne part pas dans les 20 minutes redevient donc un brouillon : jamais un « Bonsoir » envoyé le lendemain matin.
- Pour vérifier : `status = 'sent'` et `sent_at` sont remplis. Si la ligne est revenue à `mode = 'draft'`, la raison est dans `error`.
- Les agents programmés restent en brouillons tant que leurs consignes n'ont pas été mises à jour (charte, « une semaine d'essai dans les conversations »).
