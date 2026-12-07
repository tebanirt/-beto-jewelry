---
name: beto-fiche-production
description: Fiche de production imprimée pour l'atelier de Beto Jewelry (Casting Oremi, « Aurémy » à l'oral) : grandeur, pierre centrale et n° IGI, titre et couleur du métal, petites pierres et hidden gems, pierres de naissance, poinçon, gravure, rendus approuvés par le client, étapes et contrôle qualité. À utiliser quand une commande part à l'atelier, quand Rayane demande une fiche pour Oremi, ou pour mettre à jour la fiche d'une commande en production.
---

# Fiche de production (atelier)

Demandée par Casting Oremi (7 déc. 2026) : une fiche imprimée, précise, pour chaque bague.

## 1. Sources
- `orders` (description, stone, carat, metal, ring_size, notes datées : la plus récente gagne) et `clients`.
- `suivi_pierres` : n° IGI, mesures, petites pierres, statut.
- Gmail : les rendus envoyés au client et le message où il les approuve (souvent faits avec Gemini). Seulement la version approuvée ; dans le doute, le signaler.
- Leçons : `select regle from lecons where actif and domaine in ('production','general');`

## 2. Contenu obligatoire
Grandeur ; pierre centrale (forme, carat, couleur, pureté, n° IGI, mesures, griffes, fournie par) ; métal (titre et couleur, poids du modèle) ; style ; petites pierres (quantité, forme, taille, qualité, emplacement, serti) ; hidden gems (1,3 mm d'habitude) ; pierres de naissance ; **poinçon** ; **gravure** ; rendus approuvés ; étapes ; contrôle qualité.

Poinçon : au Canada, un titre (14K, 18K) poinçonné doit être accompagné d'une marque de commerce enregistrée ou en demande d'enregistrement (Loi sur le poinçonnage des métaux précieux, art. 4). Tant que la marque de Beto n'est pas confirmée, l'écrire « à confirmer ».

## 3. Règles
- Aucun prix, coût, marge ni paiement sur la fiche.
- Client : prénom + initiale. Jamais de courriel, téléphone ni adresse.
- Rien de deviné : une valeur inconnue reste vide (le PDF affiche « À COMPLÉTER » en rouge) et devient une question dans `a_completer`.
- Fiche interne : on peut la régénérer quand un fait change, en le disant à Rayane (ce qui a changé). Ce n'est pas un document client.

## 4. Fabriquer la fiche
1. Écrire `commande.json` (format : docstring et `EXEMPLE_JSON` de `tools/invoicing/fiche_production.py`) dans un dossier de travail hors du dépôt, avec les images à côté.
2. `python3 tools/invoicing/fiche_production.py commande.json Fiche-production_<Prenom>-<Initiale>.pdf`
3. Vérifier chaque page (`pdftoppm -r 60 -png`) : rien de coupé ni de superposé.
4. Enregistrer le JSON dans `orders.fiche` avec `fiche_maj_le = now()` (aucune autre colonne).
5. Envoyer le PDF à Rayane (il l'imprime pour l'atelier).

## 5. Quand la fiche part à l'atelier
`orders.fiche_envoyee_le = now()`, une note datée dans `orders.notes`, et **une copie à Rayane** chaque fois (règle du 7 déc. 2026).
