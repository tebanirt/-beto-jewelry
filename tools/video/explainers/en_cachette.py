# Adaptation (~38 s) d'une vidéo virale en espagnol (712 k vues, 6 k partages : « règle d'or : si elle a déjà choisi la
# couleur d'or, n'improvise pas »), refaite en « 3 règles avant d'acheter sa bague en cachette » (REGLES_CONTENU §0bis :
# mots, images, son et fin changés ; aucune image ni marque de l'original). Faits Beto : un ajustement de grandeur offert
# après la remise (jamais « à vie », brief §5) ; design 3D avec le client, fabrication après son approbation (brief §3).
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])

SCRIPT = dict(
    name="X_en_cachette_v1",
    voice="pocket:estelle",
    music="220", music_vol=0.22,
    gap=0.2, tail=2.4,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Tu veux faire ta demande en *cachette* ? Trois règles avant d'acheter la bague.",
             shots=[dict(clip="u:N1086738.mov", start=0.0, zoom=1.2, speed=0.8, w=1), dict(clip="u:N1085654.mov", start=0.0, zoom=1.2, speed=0.8, w=1)],
             els=[dict(type="kicker", text="EN CACHETTE", y=250, size=34, ls=8)]),
        dict(text="Un : regarde ses bijoux. Elle porte de l'or jaune tous les jours ? N'*improvise* pas en blanc.",
             shots=[dict(clip="u:C068.mov", start=5.5, zoom=1.15, cx=1000, cy=1960, speed=0.8)],
             els=[dict(type="chip", at="@Un", text="1 · LA COULEUR DE SES BIJOUX", y=330, size=38)]),
        dict(text="Deux : sa grandeur. Emprunte en douce une bague qu'elle porte, et note à quel *doigt*.",
             shots=[dict(clip="u:N1104227.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@Deux", text="2 · SA GRANDEUR", y=330, size=38)]),
        dict(text="Pas de panique si c'est un peu à côté : chez {Beto=Béto}, un ajustement de grandeur est offert après la *remise*.",
             shots=[dict(clip="u:N1106388.mov", start=0.5, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1106820.mov", start=1.0, zoom=1.15, speed=0.8, w=1)],
             els=[dict(type="chip", at="@ajustement", text="AJUSTEMENT OFFERT", y=330, size=38)]),
        dict(text="Trois : la forme. Regarde les photos qu'elle enregistre, ou demande à sa meilleure *amie*.",
             shots=[dict(clip="u:C074.mov", start=12.0, zoom=1.25, cx=1000, cy=2050, speed=0.8)],
             els=[dict(type="chip", at="@Trois", text="3 · LA FORME", y=330, size=38)]),
        dict(text="Le reste, on le dessine ensemble en {3D=trois D}, et rien n'est fabriqué avant ton *accord*.",
             shots=[dict(clip="u:N1079341.mov", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1083415.mov", start=1.0, zoom=1.15, speed=0.8, w=1)]),
        dict(text="Envoie ça à l'ami qui prépare sa *demande*.",
             shots=[dict(clip="u:C056.mov", start=5.0, zoom=1.25, cx=1030, cy=2150, speed=0.8)]),
        dict(text="Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:N1086069.mov", start=0.3, zoom=1.25, speed=0.8)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_in_secret_en_v1",
    texts=[
        "Planning to propose in *secret*? Three rules before you buy the ring.",
        "One: look at her jewelry. She wears yellow gold every day? Don't *improvise* with white.",
        "Two: her size. Quietly borrow a ring she wears, and note which *finger*.",
        "Don't panic if it's a little off: at {Beto=Bay-toe}, one resize is free after you get the *ring*.",
        "Three: the shape. Check the photos she saves, or ask her best *friend*.",
        "The rest, we design together in {3D=three D}, and nothing is made until you *approve*.",
        "Send this to the friend who's planning to *propose*.",
        "Free consultation with Rayane, link in bio.",
    ],
    swap={"EN CACHETTE": "IN SECRET", "1 · LA COULEUR DE SES BIJOUX": "1 · HER METAL COLOR", "@Un": "@One",
          "2 · SA GRANDEUR": "2 · HER SIZE", "@Deux": "@Two", "AJUSTEMENT OFFERT": "ONE FREE RESIZE", "@ajustement": "@resize",
          "3 · LA FORME": "3 · THE SHAPE", "@Trois": "@Three", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
