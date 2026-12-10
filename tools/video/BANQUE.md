# Banque vidéo de Rayane : où sont les fichiers, comment on les trie

Créée le 15 nov. 2026, à la demande de Rayane : « dis-moi comment tout te mettre dans un fichier que tu vas pouvoir toujours regarder, et structure le tout ». La liste de ce qu'il doit filmer est dans `LISTE_A_FILMER.md`.

## Le dossier

Google Drive du compte betojewlz@gmail.com, dossier **« Beto — Banque vidéo »** (`1n_dUUOzq2X02WoM4veS3BENGWM3qe2oR`).

| Dossier | ID | Contenu |
|---|---|---|
| 00 · À trier (dépose tout ici) | `1J_QFQkOLI5p1_pco_47F93UVUb3_cu5P` | Tout ce que Rayane dépose depuis son téléphone |
| 01 · Face caméra | `1CgRD-STJKTPxdWKprXTt4AbcvJKGy7xN` | Accroches, réponses aux commentaires |
| 02 · Messages vocaux | `1Ky1mb-dVfmNJvVsHphxkxehmwW-JX6Oh` | Histoires de clients (sans nom), explications |
| 03 · Bagues finies — plateau tournant | `15InYSQeKgaCPa-LuSF92Xkk1ebBc7yL2` | Tour complet, gros plans, écrin |
| 04 · Bagues portées — mains (annulaire) | `14HGh99tmvW_rN2xF03HpvCgeNsnKPuha` | Bague à l'annulaire, jamais à l'auriculaire |
| 05 · Pierres seules — coupes et carats | `1ihrabdZktOX_Pr_CymJoVJQj5vZD-Ity` | Une coupe par plan, les carats sur l'annulaire |
| 06 · Atelier — du 3D à la bague | `1Sbq-SQndYrVe5XBUI1WPdTS8hFsBPeLz` | MatrixGold, cire, fonte, sertissage, polissage |
| 07 · Consultation et bureaux | `1eOfyjDBp0wFE-l6uq8Vn4_-PeMsuV_xC` | Avenue Union, boulevard Cavendish, la salle |
| 08 · Remises et réactions (avec accord écrit) | `17gl1ec2CB-xH1TR-rEOrh0aDljWVouMD` | Avec le niveau d'accord dans le nom du fichier |
| 09 · Montréal | `1Z-VuQzDOgbluvTQAGa0LZ8xGPmZGPJ7P` | Extérieurs filmés par Rayane |
| 10 · Photos fond neutre | `1WpOrLjjCgL6X1K6Mseerc4P5xc6zQt8L` | Photos pour le site et les carrousels |
| 11 · Musique Epidemic Sound | `15Kwr43pOktr49rwRXeX4WjoXvs-kmwe1` | Pistes téléchargées par Rayane (forfait Business) ; l'agent les copie dans `music/epidemic/` avec leur tempo |
| 12 · B-roll Benny (Observa) — centre-ville | `1ocC_mMXU4bH8bgfyqL5AB4VrbUJUECD5` | 56 plans (8 déc. 2026) : CAD au portable, écrins sur fond bleu, bagues tenues dans le gant, établi (scie, lime, ponçage, griffes), polissage |
| 13 · Montages Benny (Observa) — Video V1 à V8 | `1EUSXI5LjyKv6jC8Ek4iT04IcwR9P0FFb` | Les 8 montages pub de 26 s (référence, pas des plans bruts) |
| 14 · B-roll Benny (Observa) — consultation (ancien Frame) | `1PJeSeAxrF-BdwUy7HkCcKOBLeKZGCbae` | Copie des 41 plans de la consultation au bureau |
| 99 · Déjà utilisé | `1SCs1ccnESFUCFRixpYAR81Kq5llQ0E2_` | Après usage dans un reel (on peut réutiliser un plan, jamais le même montage) |

Les dossiers 12 à 14 sont des copies faites le 8 déc. 2026 (« enregistre-les tous dans le drive, c'est très important ») : les originaux d'Observa (dossier « Frame » `1w-XwO_5-ELvI2BD7lWnYFFrcDo9zTJsX` et les deux liens envoyés par Rayane) appartiennent à Observa et peuvent disparaître ; les copies sont à betojewlz@gmail.com.

## Inventaire complet : table Supabase `banque_plans` (8 déc. 2026)

Demande de Rayane (8 déc. 2026) : « un inventaire complet des b-rolls qu'on a, des scènes qu'on a, des shots qu'on a, pour que tu puisses les retrouver plus facilement ». Chaque fichier a une ligne dans la table privée `banque_plans` : code, fichier, `drive_id`, dossier, scène, description, durée, format, qui est à l'image, usages, restrictions, qualité (1 à 5), nombre de reels publiés qui l'utilisent, et `exclu`.

- Les codes : `N<numéro>` = dossier 12 (fichier `Frame0<numéro>.mov`), `F<numéro>` = dossier 14 (même règle), `MV1` à `MV8` = dossier 13, `C0xx` et `J1` à `J3` = studio et bureau, `X_…` = exclu.
- Trouver des plans : `select code, description, duree_s, restrictions from banque_plans where not exclu and scene = 'etabli_scie' order by qualite desc, deja_publie;`
- Avant de monter un plan : vérifier `exclu = false`, lire `restrictions` et préférer `deja_publie` bas.
- Un nouveau fichier reçu reçoit sa ligne le jour même (étape 5 du tri ci-dessous).

| Scène (`scene`) | Plans | Les meilleurs (qualité 5) |
|---|---|---|
| `studio_tournant`, `studio_groupe` : bagues finies au plateau tournant, 4K ProRes | 22 | C041 à C043 (Benny 2 ct), C056 et J1 à J3 (Jobby 4 ct), C064 (les 4 bagues), C074 et C075 (ovale, pierre cachée), C079, C080, C082 (marquise 3 ct, anneau européen, tête florale), C083 et C084 (marquise en or jaune) |
| `cad_ordi` : CAD au portable, plans serrés | 14 | N1080839, N1081159 (longs), N1078916 |
| `visage_portable` : un homme au portable (**à confirmer : Rayane ?**) | 3 | N1082038, N1082758 |
| `ecrin_bleu` : écrin sur fond bleu marine | 7 | N1086069, N1086224, N1085654 |
| `bague_gants_bleu` : bague tenue dans le gant noir, fond bleu | 5 | N1087307 (ovale), N1089094 (pierre carrée pavée, 16,9 s) |
| `etabli_scie`, `etabli_lime`, `etabli_poncage`, `etabli_griffes` : l'établi | 25 | N1104119 (scie), N1108791 (ponçage), N1110865 (griffes) |
| `polissage` : moteur de polissage | 2 | N1113049 |
| `consultation_bureau`, `consultation_mains`, `cad_consultation` : la consultation | 19 | F1620314 (Rayane, visage net : 1,1 premières secondes seulement), F1632098 (Rayane prend une bague pavée). Exclus : F1631850, F1631226, F1631638 et la plupart des plans « mains » (réglette ou baguier sur les doigts de la cliente), F1626602 et F1627599 (autre marque) ; voir `footage_rules.py` |
| `essai_bague` : bague passée au doigt | 10 | F1632578 (vérifier le doigt) |
| `plateau_diamants`, `plateau_bagues`, `ecrin_lumineux`, `poignee_main`, `bureau_table`, `bureau` | 15 | F1656960 (déjà dans 9 reels : à varier), F1630385 (poignée de main), C038 à C040 (bureau) |
| `montage_pub` : montages d'Observa | 8 | Référence seulement |
| `a_decrire` | 2 | C072, C073 : à regarder |

Les gros fichiers du studio (1 Go et plus) se lisent par l'adresse de téléchargement direct de Drive, morceau par morceau. Le 8 déc. 2026, Google a bloqué ces téléchargements (« Quota exceeded ») après trop de lectures en peu de temps : lire un seul fichier à la fois, une seule fois, et garder une copie locale du passage utile.

## Jamais dans une vidéo

Règle de Rayane (8 déc. 2026) : « C'était pour envoyer à des clients pour des suivis. C'est des vidéos qui ne devraient être dans aucune vidéo. » Les vidéos de suivi envoyées aux clients (la pierre devant son certificat IGI, la fonte dans la main, le rendu 3D envoyé au client) ne vont dans aucune vidéo publiée, aucune pub et aucun carrousel. Celles de la racine du Drive (IMG_6185, IMG_6183, IMG_3965, IMG_6137, IMG_6075, IMG_6041, VIDEO-2026-12-03-21-25-15) sont marquées `exclu` dans `banque_plans`. Le connecteur Drive ne peut pas les mettre à la corbeille (elles n'ont pas été créées par lui) : c'est Rayane qui les supprime dans Drive. Une nouvelle vidéo de suivi client reçue : ligne `exclu`, jamais montée.

## Le tri (fait par l'agent vidéo chaque matin, tâche « Production quotidienne des reels »)

1. Lister « 00 · À trier ».
2. Pour chaque fichier, regarder une image et lire la ligne de Rayane (nom du fichier ou message vocal) : quoi, coupe, carat, métal, modèle, labo ou naturel, couleur, accord du client.
3. Le renommer : `AAAA-MM-JJ_dossier_coupe-carat-métal_modèle_description` (ex. `2026-11-16_03_ovale-2ct-orblanc18k_solitaire_tour-complet.mov`).
4. Le déplacer dans son dossier.
5. Lui donner sa ligne dans `banque_plans` (scène, description, qualité, restrictions), et la noter dans la table ci-dessous (pour une bague, la fiche qui servira sous un prix).
6. Refuser en le signalant à Rayane : bague à l'auriculaire, visage d'un client sans accord, numéro de certificat lisible, écran d'une autre marque. Le fichier reste dans « 00 · À trier ».
7. Une vidéo de suivi envoyée à un client : ligne `exclu` dans `banque_plans`, jamais montée (voir « Jamais dans une vidéo »).

## Index des fichiers reçus

| Date | Fichier | Dossier | Fiche (coupe, carat, métal, modèle, pierre) | Accord client | Utilisé dans |
|---|---|---|---|---|---|
| 2026-11-18 | `2026-11-18_07_bureau_table-ecran-design3d_C038.mov` | 07 | Bureau : table, écran mural avec un design 3D client, Apple Log 2 | Écran : prénom d'un client et sa bague, jamais en gros plan | Étalonné (DONNEES §25), pas encore publié |
| 2026-11-18 | `2026-11-18_07_bureau_table-ecran_C039.mov` | 07 | Bureau : table et écran (gros plan de bague flou vers 7,5 s) | Idem | Pas encore publié |
| 2026-11-18 | `2026-11-18_07_bureau_ecrins-pochette-evaluation_C040.mov` | 07 | Bureau : écrins, pochette d'évaluation du gemmologue | — | Pas encore publié |
| 2026-11-19 | `A001_11190117_C041.mov` (dossier « Bague vidéo pro ») | 03 | Benny : marquise 2 ct labo E VVS2, or blanc 14k, anneau torsadé serti, halo caché, griffes serties ; tour complet | — | R_laquelle, AD_multi_groupe |
| 2026-11-19 | `A001_1119011x_C042` à `C044` (« Bague vidéo pro ») | 03 | Benny, face, profil et anneau | — | AD_B_prix, B1, B2, B3, AD_multi_2bagues, AD_benny_15 |
| 2026-11-20 | `A001_11200841_C056.mov` (« Bague vidéo pro ») | 03 | Jobby : marquise 4 ct labo E VVS2, or jaune 14k, tête florale, halo caché, accents marquise ; tour | — | R_laquelle, AD_multi_groupe |
| 2026-11-20 | `A001_11200855_C064.mov` (« Bague vidéo pro ») | 03 | Les 4 bagues ensemble (Benny, Jobby, large jonc blanc, marquise or jaune et jonc pavé) ; filmé serré | — | R_laquelle, AD_multi_groupe, boucle et photos du site |
| 2026-11-20 | `A001_11200859_C067.mov` (« Bague vidéo pro ») | 03 | Marquise en or jaune avec son jonc pavé : fiche et prix à demander | — | R_laquelle |
| 2026-11-20 | `A001_11200856_C066.mov` (« Bague vidéo pro ») | 03 | Les 4 bagues, 2e prise (filmée aussi serrée que C064) | — | Couvertures de R_laquelle et AD_multi_groupe |
| 2026-11-20 | `A001_11200859_C068.mov` (« Bague vidéo pro ») | 03 | Marquise en or jaune avec son jonc pavé, tour de 11 s (`DUO68W`, zoom 1,4) | — | Pas encore publié |
| 2026-11-20 | `A001_11200903_C069.mov` (« Bague vidéo pro ») | 03 | Collier prénom en or jaune dans son écrin : on lit le prénom de la cliente | Accord donné le 21 nov. 2026 (`FAITS.md`) | Pas encore publié |

## Problème au 15 nov. 2026 : Drive plein

Le Drive de betojewlz@gmail.com a dépassé son espace : la création d'un Google Doc a été refusée (« storage quota has been exceeded »). Tant que Rayane n'a pas libéré de l'espace ou pris un forfait Google One (décision d'argent : la sienne), il ne peut pas y déposer de vidéos. En attendant, il envoie ses vidéos directement dans le chat Claude.

| 2026-11-26/27 | `A001_11262351_C074` à `C077` (« Bague vidéo pro ») | 03 | Ovale à halo caché, or jaune, avec une petite pierre verte cachée à l'intérieur de l'anneau, au plateau tournant (4K, 24 i/s, Rec.709) | **À demander** : la pierre verte, le carat, le métal, et si c'est la bague d'un client, son accord | Boucle A1_ovale_pierre_cachee (montée le 27 nov.) |
| 2026-11-27 | `A001_11270000_C079`, `C080`, `C082` (« Bague vidéo pro ») | 03 | Marquise de 3 carats (Rayane, 27 nov.), anneau européen (base carrée), tête florale, pont serti de petites pierres, pierre verte dans l'anneau. Ce n'est pas la bague de Jobby. C079 : plateau tournant, face et profil ; C080/C082 : tête florale vue de dos | Diamant de laboratoire ou naturel, métal et accord du client : à confirmer | A3a, A3b, A3c (27 nov., versions _APP) |
| 2026-11-27 | `A001_11270018_C083`, `C084` (« Bague vidéo pro ») | 03 | Marquise solitaire en or jaune, anneau de petites marquises et de petits ronds | À confirmer : carat, métal, nature des pierres | Boucle A2_marquise_anneau (montée le 27 nov.) |
| 2026-11-27 | `IMG_6041.mov` (racine du Drive) | — | **Exclu le 8 déc. 2026** : vidéo de suivi envoyée à un client (voir « Jamais dans une vidéo ») | — | Jamais |

**Au 20 nov. 2026** : « 00 · À trier » contient aussi `Beto-Jewelry_Recu-depot_Ryan.pdf`, un reçu de dépôt client. Ce n'est pas une vidéo : il reste là, signalé à Rayane, pour qu'il le range dans la comptabilité. Les plans de bagues arrivent dans le dossier partagé « Bague vidéo pro » (`1ewW4YxZnK3wXCjxVP_xVHQDkezG_-3Aw`), où ils restent, puisque Rayane y dépose ses fichiers. Ils sont notés ci-dessus. C066, C068 et C069 sont arrivés le 20 nov. au soir. C060 manque encore.

