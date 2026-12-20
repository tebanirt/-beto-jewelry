# Méthode de production, version courte

La version complète (rythme de la semaine, gabarits, contrôle de qualité) est dans `../../video-system/10_systeme_hebdomadaire.md`.

## Ce qui a marché pendant le sprint

1. **Télécharger les clips d'origine** du Drive dans un dossier de travail. Ne jamais les modifier.
2. **Faire une planche-contact** de chaque clip (10 images par clip) pour choisir les moments sans tout regarder.
3. **Décrire la vidéo en quelques lignes** : clip, entrée, durée, zoom, centre, texte. Le script `../04_EDITING/scripts/render.py` fait le reste.
4. **Vérifier une image par plan** avant d'accepter le rendu : la bague est-elle entière, le texte la couvre-t-il, le texte se lit-il.
5. **Rendre les variantes** : français, anglais, sans texte, autre première image. Elles coûtent presque rien une fois la coupe choisie.
6. **Envoyer à Rayane.** Il ajoute le son dans l'app et publie.

## Temps réel mesuré

- Téléchargement de 12 clips (9 Go) : 20 secondes.
- Rendu d'une vidéo de 14 s : environ 35 secondes.
- Le reste du temps : choisir les plans et vérifier les images.

## Règles gardées

- 24 images par seconde, vitesse réelle du plateau, coupes franches.
- Texte : au moins 0,7 s + 1 s par 13 caractères, jamais moins de 2 s.
- Aucun texte qui affirme un fait non confirmé (pierre, carat, prix).
- Aucune musique dans le fichier sans licence.
