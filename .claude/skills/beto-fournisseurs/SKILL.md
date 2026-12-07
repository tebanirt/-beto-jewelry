---
name: beto-fournisseurs
description: Annuaire et règles des fournisseurs et partenaires pro de Beto Jewelry (diamants de laboratoire, pierres précieuses des hidden gems, atelier de fonte et de sertissage, graveur, joailliers à qui Rayane fait des designs), et préparation des demandes de prix, de disponibilité et des commandes par WhatsApp ou texto, avec leur suivi. À utiliser dès qu'il faut une pierre, un prix fournisseur, une relance fournisseur, une commande de petites pierres après le rapport technique, ou quand Rayane écrit #prod au sujet d'un fournisseur.
---

# Fournisseurs et partenaires pro

## 0. Avant de commencer
- Leçons actives : `select regle from lecons where actif and domaine in ('fournisseurs','production','general');` (Supabase, projet `fhhejedclvxyqhwofnut`).
- Coordonnées : table privée `contacts_pro`. **Jamais de numéro de téléphone dans ce dépôt public.** Un contact manquant : le demander une fois à Rayane, puis l'ajouter à `contacts_pro`.

## 1. Qui fait quoi
| Contact | Rôle | Canal |
|---|---|---|
| Vatsal (Divine Diamond Inc) | Diamants de laboratoire **seulement** : pierre centrale et petits diamants | WhatsApp, en anglais |
| Ripana | Petites pierres précieuses des **hidden gems** (pas les grosses pierres de centre) | à confirmer |
| Casting Oremi (« Aurémy » à l'oral) | Impression, fonte, finition, sertissage ; reçoit la fiche de production | à confirmer |
| Graveur | Gravure à la main | texto |
| Hossein Bijoutier, Sabrina (joaillière) | Joailliers à qui Rayane fait des designs (clients pro, pas des fournisseurs) | — |

Autres fournisseurs du brief (§6) : Fonte LB (fonderie), PDCgems, Naaz, gemmologue. Une pierre précieuse de centre (saphir, émeraude…) : demander à Rayane quel fournisseur.

## 2. Suivi : une ligne par demande
Table `suivi_pierres` : `order_id`, `client_nom`, `categorie` (`centrale`, `petites`, `couleur`, `pret`, `echange`), `description`, `igi`, `mesures`, `fournisseur`, `statut` (`a_demander` → `demandee` → `en_stock_fournisseur` ou `commandee` → `recue`), `question_en_attente`, `derniere_relance_le`, notes datées.
- La tâche programmée « Suivi fournisseur de pierres (Vatsal) » lit le WhatsApp de Vatsal chaque heure (7 h à 23 h), relie chaque pierre à son client et prépare les relances. Ne pas refaire son travail : lire `suivi_pierres` et lui laisser Vatsal.
- Une seule relance par sujet et par jour.

## 3. Envoi des messages
- **Aujourd'hui** : les messages sont préparés et Rayane les envoie lui-même.
- **Proposé, en attente de l'accord de Rayane** : les demandes de prix et de disponibilité partent seules ; une commande part seulement sur son « go ». Tant que la règle n'est pas inscrite dans le brief, rien ne part seul.
- WhatsApp d'affaires (Bird, numéro de Beto en coexistence avec l'app) : écrire librement seulement dans les 24 h qui suivent le dernier message du fournisseur ; sinon il faut un modèle « utility » approuvé par Meta (aucun pour l'instant).

## 4. Modèles de messages (courts, faits seulement)
- Pierre centrale (Vatsal, anglais) : « Hi Vatsal, for a client: lab-grown <shape> <carat> ct, E VVS2, IGI certified<, max <L × l> mm>. Do you have it, and what's the price? Thank you! »
- Petits diamants après le rapport technique (Vatsal) : une ligne par taille, « <qté> × <forme> <mm> mm, E VVS2 », puis « for <prénom du client> ».
- Hidden gems (Ripana) : une ligne par pierre, « <qté> × <pierre> <forme> <mm> mm » (1,3 mm d'habitude), puis disponibilité et prix.
- Relance : une phrase, avec le client, la forme, le carat et l'IGI s'il existe.

## 5. Argent
Jamais accepter un prix, payer, ni écrire un coût dans `orders` ou `payments` sans Rayane (skill `beto-comptabilite`). Un prix reçu va dans les notes de `suivi_pierres`, puis à Rayane.
