---
name: beto-fiche-production
description: Fiches de production de Beto Jewelry. (1) La fiche atelier d'une seule page, remise à Casting Oremi (« Aurémy » à l'oral) : grandeur, titre et couleur du métal, pierre centrale et ses mesures (n° IGI), petites pierres, hidden gems et pierres de naissance, poinçon, gravure, photo des bagues. (2) La fiche de suivi, du côté de Rayane : étapes, grammes, contrôle. À utiliser quand une commande part à l'atelier, quand Rayane demande une fiche pour Oremi, ou pour mettre à jour la fiche d'une commande en production.
---

# Fiches de production

Casting Oremi a demandé une fiche imprimée et précise pour chaque bague (7 déc. 2026). Rayane a précisé le 8 déc. 2026 qu'il y a **deux fiches distinctes** :

| Fiche | Pour qui | Contenu | Script |
|---|---|---|---|
| **Fiche atelier** (la principale) | Remise directement à Oremi | **Une seule page**, seulement ce qu'il faut pour fabriquer, avec une photo des bagues | `tools/invoicing/fiche_atelier.py` |
| Fiche de suivi | Rayane seulement | Étapes faites ou non, grammes, calculs, contrôle final, questions internes | `tools/invoicing/fiche_production.py` |

Quand Rayane demande « la fiche pour Oremi » ou « la fiche technique pour l'atelier », c'est la **fiche atelier**. La fiche de suivi se fait seulement s'il la demande.

## 1. Sources
- `orders` (description, stone, carat, metal, ring_size, notes datées : la plus récente gagne) et `clients`.
- `suivi_pierres` : n° IGI, mesures, petites pierres, statut.
- Le rapport technique MatrixGold (« Tech Report ») envoyé par Rayane : nombre et taille des pierres, poids, vues du fichier, carte des pierres. Attention : le siège du fichier peut être plus grand que la pierre (ex. sièges de 1,9 mm pour des pierres de 1,8 mm) ; la taille de la pierre est celle que donne Rayane. Le carat de la pierre centrale du rapport est une estimation : prendre celui du certificat.
- Gmail : les rendus envoyés au client et le message où il les approuve (souvent faits avec Gemini). Seulement la version approuvée ; dans le doute, le signaler. Sans rendu approuvé, prendre la vue du fichier du rapport MatrixGold, légendée « Fichier ».
- Leçons : `select regle from lecons where actif and domaine in ('production','general');`

## 2. Fiche atelier : contenu
Une page, étiquettes bilingues (français · anglais) :
- grandeur (taille de doigt) de chaque bague ;
- titre et couleur du métal ;
- pierre centrale : forme, carat, couleur et pureté, n° IGI, mesures, griffes ;
- petites pierres : quantité, forme, taille, emplacement ;
- hidden gems et pierres de naissance : lesquelles, taille (1,3 mm d'habitude), sur quelle bague ;
- poinçon et gravure (texte de gravure pas encore reçu : « À suivre · To follow ») ;
- une photo de la bague ou des bagues, et la carte des pierres si elle existe ;
- au plus 2 ou 3 notes courtes utiles à l'établi (ex. « toutes les pierres sont fournies par Beto Jewelry »).

**Jamais sur la fiche atelier** : étapes à cocher, grammes et poids pour les calculs, prix, coûts, questions internes, coordonnées du client. Les questions restent dans la réponse à Rayane.

Poinçon : au Canada, un titre (14K, 18K) poinçonné doit être accompagné d'une marque de commerce enregistrée ou en demande d'enregistrement (Loi sur le poinçonnage des métaux précieux, art. 4). Tant que la marque de Beto n'est pas confirmée, le dire à Rayane.

## 3. Règles communes
- Aucun prix, coût, marge ni paiement.
- Client : prénom + initiale. Jamais de courriel, téléphone ni adresse.
- Rien de deviné : une valeur inconnue reste vide et devient une question à Rayane.
- On peut régénérer une fiche quand un fait change, en disant à Rayane ce qui a changé. Ce n'est pas un document client.

## 4. Fabriquer la fiche atelier
1. Écrire `atelier.json` (format : docstring et `EXEMPLE_JSON` de `tools/invoicing/fiche_atelier.py`) dans un dossier de travail hors du dépôt, avec les images à côté (vues recadrées du rapport MatrixGold ou rendus approuvés).
2. `python3 tools/invoicing/fiche_atelier.py atelier.json Fiche-atelier_<Prenom>-<Initiale>.pdf`. Le script refuse une fiche de plus d'une page : raccourcir les textes, réduire `hauteur_images` (ex. 0,8) ou fondre deux lignes. `FICHE_APERCU=1` dessine quand même, pour voir où ça déborde.
3. Vérifier la page (`pdftoppm -r 80 -png`) : rien de coupé ni de superposé.
4. Enregistrer le JSON dans `orders.fiche` sous la clé `atelier` (la fiche de suivi, si elle existe, sous la clé `suivi`), avec `fiche_maj_le = now()`.
5. Envoyer le PDF à Rayane (il l'imprime ou l'envoie à l'atelier).

La fiche de suivi se fait de la même façon avec `fiche_production.py` (format dans son `EXEMPLE_JSON`).

## 5. Quand la fiche part à l'atelier
`orders.fiche_envoyee_le = now()`, une note datée dans `orders.notes`, et **une copie à Rayane** chaque fois (règle du 7 déc. 2026). Le courriel de commande à Oremi (castingoremi@hotmail.com) suit le format de Rayane : objet « BETO RAYANE — <PRÉNOM> <TITRE> <Y/W/R> », en anglais, fichier STL joint par Rayane.
