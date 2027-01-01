# App de Lauren (demandée par Rayane le 1er janv. 2027)

L'espace `/admin/lauren`, installable sur un téléphone, avec une alerte quand un brouillon Gmail attend depuis plus de 2 minutes.

## Mise en route (dans cet ordre)

1. Appliquer `schema.sql` dans Supabase (ajouts seulement, rien n'est modifié).
2. Fusionner la branche vers `main`.
3. Rayane crée l'accès de Lauren sur `/admin/team`.
4. Rayane ouvre le projet Apps Script de betojewlz@gmail.com, ajoute un fichier, y colle `Code.gs`, puis lance une fois `installerApp` et accepte l'accès à l'agenda.
5. Sur le téléphone : ouvrir `betojewelry.com/admin/lauren`, « Ajouter à l'écran d'accueil », ouvrir l'app, se connecter, toucher « Turn on alerts ».

## Règles

- Un courriel part seulement quand une personne connectée l'a lu et a touché « Send », puis « Yes, send ». Si le brouillon a changé depuis la lecture, il ne part pas.
- Alertes de 8 h à 21 h : une après 2 minutes, un seul rappel après 3 heures, et la journée en une ligne à 8 h 30.
- `client_cards` : où on en est, la prochaine étape, qui doit agir, et la mise en garde (surprise, aucun courriel…). Toute session ou tout agent qui change l'état d'une bague met cette fiche à jour, en anglais.
- Les clés des alertes sont créées par le serveur et restent dans la table privée `app_state`.
