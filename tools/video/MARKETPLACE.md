# Annonces Facebook Marketplace : modèle et règles

Pour chaque bague, une annonce séparée : jamais plusieurs bagues dans la même annonce. Elle contient les photos (`stills_pick.py`) et un texte à coller.

## Règles (demandées le 21 nov. 2026)
- **Certificat IGI : oui.** Il est mentionné pour la pierre centrale (dès 1 carat).
- **Certificat d'authenticité pour l'assurance : jamais dans l'annonce.**
- **Garantie de 12 mois : jamais dans l'annonce.**
- **La fin de l'annonce est toujours « Écrivez-moi pour plus d'infos. » / « Message me for more info. »**, à la première personne, puisque l'annonce est publiée depuis un profil personnel. Pas de bloc sur la consultation, les bureaux ou la livraison : ça se dit en message.
- Le français d'abord, puis l'anglais (Charte de la langue française).
- « De laboratoire » à côté de chaque « diamant », petites pierres comprises : « diamant » seul veut dire naturel. Pour les petites pierres, jamais de carat total : seulement le nombre ou la taille en mm, la forme et la qualité (brief §5).
- Le champ Prix contient seulement le chiffre. « + taxes » est écrit dans la description.
- Seulement des faits confirmés par Rayane. Ce qu'on ne sait pas reste entre [crochets] et l'annonce n'est pas publiée tant que ce n'est pas rempli.
- Jamais le nom du client dans l'annonce. Une pierre dont la nature n'est pas confirmée (la pierre rose cachée de Benny) n'est pas mentionnée.

## Qualité des photos (Rayane, 1er déc. 2026 : « trop saturées de blanc… pas assez de profondeur… un peu blurry… une belle vue de face, la première photo que les gens voient, c'est la plus importante »)
- Toujours `studio_still.py` (plus `stills_pick.py` seul) : fond noir profond, courbe en S, contraste local, or réchauffé, hautes lumières adoucies pour garder les facettes, netteté fine sur la bague seulement, fond lissé, léger vignetage. Rien n'est ajouté ni retiré de la bague.
- **Jamais d'agrandissement** : la photo garde les vrais pixels de la vidéo 4K (1 200 à 2 048 px de côté). Agrandir rendait les photos floues.
- **Photo 1 = vraie vue de face** : `studio_still.py front` cherche dans chaque image de la vidéo la plus symétrique et la plus nette, et la cadre au centre (la bague occupe environ 70 % de la photo).
- Vidéos de 6 s : `studio_clip.py`, niveau « medium » par défaut (1er déc. : « les vidéos sont trop sombres » ; `BETO_LEVEL=bright` pour plus clair).
- Chaque photo envoyée séparément (Rayane : « sépare chaque photo »), dans l'ordre : face, face éclat, trois quarts, profils, dos.

## Modèle (format donné le 1er déc. 2026)
```
<Titre : Bague de fiançailles <modèle> <carat> ct, diamant de laboratoire, or <couleur> <14k|18k>>

<Une phrase : le modèle>, faite sur mesure à Montréal.

· Diamant de laboratoire de <carat> carats, taille <coupe>, couleur E, pureté VVS2
· Certificat IGI pour la pierre centrale
· Or <couleur> <14k|18k> (disponible en or blanc ou or rose)
· <détail du modèle : tête, halo caché, anneau, pont…>
· Gravure gratuite à l'intérieur de la bague

Prix : <prix> $ + taxes.

Fabriquée sur commande, à votre taille : design 3D en 48 h, prête en 2 à 3 semaines après votre approbation (période des Fêtes).
Inclus : une mise à grandeur offerte après la remise, et le nettoyage et le polissage à vie.
Écrivez-moi pour plus d'infos.

English:

<the same in English> … Price: $<price> + taxes. … Message me for more info.
```
« + taxes » reste dans le texte (règle du 21 nov.) ; le champ Prix de Marketplace contient seulement le chiffre.

## Annonces faites
- Benny : marquise 2 ct, or blanc 14k, 2 600 $ + taxes (21 nov. 2026).
- Joberson (« Jobby ») : marquise 4 ct, tête florale, or jaune 14k, 3 350 $ + taxes (21 nov. 2026).
- Marquise en or jaune avec son jonc pavé (l'ensemble) : 4 000 $ + taxes ; carat, 14k ou 18k et nature de la pierre encore à confirmer.
- Jonc large en or blanc 14k : 2 200 $ + taxes ; pas encore de photo seule (seulement dans les plans de groupe).

Les prix ci-dessus sont des prix des Fêtes (Rayane, 21 nov. 2026) : voir FAITS.md.

## Annonces préparées le 1er déc. 2026 (photos 2048 px tirées des originaux 4K, vidéo de 6 s en 4:5 : face puis dos)
- Solitaire rond 3 ct, diamant de laboratoire rose vif (Vivid Pink), or jaune 14k, monture cathédrale à 6 griffes, tête florale : **2 800 $ + taxes** (prix Marketplace donné par Rayane, 22 nov.). Prête à publier.
- Ovale 3,5 ct, diamant de laboratoire E VVS2, halo caché, or jaune 14k : 2 350 $ est le prix de la vente au client ; le prix de l'annonce et l'accord du client restent à confirmer par Rayane.
- Marquise 3 ct, diamant de laboratoire E VVS2 IGI, or jaune 14k, monture cathédrale, tête florale, halo caché, pont serti, anneau européen (Euro shank) : **3 000 $ + taxes** pour l'annonce (donné le 1er déc. ; le client a payé 2 850 $, soumission BJ-2026-1111). Bague d'un client, demande surprise : rien avant la demande et son accord.
- Marquise solitaire sur anneau de petites marquises et de petits ronds, or jaune : carat, titre de l'or, nature des petites pierres et prix à confirmer.
- La pierre verte cachée dans l'anneau (ovale et marquise 3 ct) n'est jamais mentionnée tant que Rayane n'a pas dit ce que c'est.
- Outils : `still.py` et `cropbox.py` (recadrage carré autour de la bague entière, d'après `ringframe.extents`) ; ils restent dans le dossier de travail.

## Photos des vidéos pro de Rayane (14 déc. 2026)
- Les vidéos du Drive « Bague vidéo pro » sont déjà éclairées et étalonnées par Rayane : **étalonnage léger seulement** (netteté légère, +3 % de couleur au plus). La courbe sombre de `studio_still.py` ne s'applique pas à ces vidéos.
- Aucune photo ni image de vidéo où la gravure intérieure personnelle d'un client (initiales, chiffres) se lit. Vérifier en pleine résolution.
- Vidéo de l'annonce : 4:5 (1080 × 1350), environ 20 s, tous les angles, la pierre qui brille en main au début et à la fin, puis le logo. Assez légère pour un courriel (environ 5 Mo).
- Courriel à Lauren toujours en anglais ; elle fait ses changements dans sa propre discussion.

## Annonce préparée le 14 déc. 2026
- Marquise 4 ct gravée à la main, diamant de laboratoire E VVS2 IGI, or jaune 14k, monture cathédrale, 6 griffes d'aigle, gravure sur les 3/4 du tour (partie lisse pour la mise à grandeur), anneau de 2,75 mm bordé de milgrain : **3 150 $ + taxes** (Rayane, 14 déc.). Bague d'un client, demande surprise : rien avant la demande et son accord. Les pierres cachées de ce client ne sont pas dans l'annonce.
