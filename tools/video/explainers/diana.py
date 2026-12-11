# Adaptation (~42 s) d'une vidéo espagnole de 2,7 M de vues (« la bague de Lady Di », veille du 10 déc., BANQUE_FORMATS §4).
# On garde l'idée (la bague la plus célèbre venait d'un catalogue) ; mots, images (nos plans), son et fin sont à nous.
# Faits (lus le 11 déc. 2026) : en 1981, Diana choisit sa bague de fiançailles dans le catalogue d'un joaillier de Londres
# (n'importe qui pouvait acheter la même) ; saphir ovale de Ceylan de 12 ct entouré de 14 diamants, or blanc 18 ct ;
# fiançailles annoncées le 24 févr. 1981 ; en 2010, le prince William demande Kate Middleton en mariage avec cette bague.
# Sources : The Knot, « Everything You Didn't Know About Princess Diana's Engagement Ring » ; Hello! (21 févr. 2022) ;
# Town & Country (bague « de catalogue »). Le nom du joaillier n'est pas dit (jamais une autre marque). Aucun prix.
# Pendant la description de sa bague : plans neutres (CAD, établi), jamais une bague de Beto présentée comme la sienne.
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_diana_catalogue_v1",
    voice="pocket:estelle",
    music="228", music_vol=0.22,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="La bague de fiançailles la plus *célèbre* du monde ? N'importe qui pouvait l'acheter.",
             shots=[dict(clip="b1657215", start=0.0, zoom=1.15, speed=0.6, w=1), dict(clip="u:C074.mov", start=1.0, zoom=1.25, cx=1000, cy=2050, speed=0.8, w=1)],
             els=[SCRIM_TOP, dict(type="kicker", text="L'HISTOIRE", y=250, size=34, ls=8),
                  dict(type="title", text="1981", y=440, size=170, italic=True, color=GOLD, push=True)]),
        dict(text="En {1981=mil neuf cent quatre-vingt-un}, Diana choisit sa bague… dans le *catalogue* d'un joaillier de Londres.",
             shots=[dict(clip="u:N1085654.mov", start=0.0, zoom=1.2, speed=0.8, w=1), dict(clip="u:N1086224.mov", start=0.0, zoom=1.2, speed=0.7, w=1)],
             els=[dict(type="chip", at="@catalogue", text="UN CATALOGUE", y=330, size=38)]),
        dict(text="Un saphir ovale de douze carats, entouré de quatorze *diamants*.",
             shots=[dict(clip="u:N1079929.mov", start=0.0, zoom=1.15, speed=0.75)],
             els=[dict(type="chip", at="@saphir", text="SAPHIR 12 CT · 14 DIAMANTS", y=330, size=38)]),
        dict(text="Pas une création unique : n'importe quel client pouvait commander la *même*.",
             shots=[dict(clip="b1621780", start=0.0, zoom=1.15, speed=0.7, w=1), dict(clip="b1622069", start=0.0, zoom=1.15, speed=0.7, w=1)]),
        dict(text="En {2010=deux mille dix}, son fils la donne à {Kate=Kéïte}. Même bague, nouvelle *histoire*.",
             shots=[dict(clip="u:N1111077.mov", start=0.0, zoom=1.15, speed=0.7, w=1), dict(clip="u:N1110923.mov", start=0.0, zoom=1.15, speed=0.7, w=1)],
             els=[dict(type="chip", at="@donne", text="2010", y=330, size=44)]),
        dict(text="La plus célèbre… mais une bague de *catalogue*.",
             shots=[dict(clip="u:N1104619.mov", start=0.0, zoom=1.15, speed=0.8)]),
        dict(text="La tienne ne sera dans *aucun* catalogue : Rayane la dessine en 3D, juste pour toi.",
             shots=[dict(clip="u:N1078916.mov", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1080490.mov", start=0.0, zoom=1.15, speed=0.8, w=1)],
             els=[dict(type="chip", at="@aucun", text="AUCUN CATALOGUE", y=330, size=38)]),
        dict(text="Catalogue, ou sur *mesure* ? Dis-le en commentaire.",
             shots=[dict(clip="u:C056.mov", start=5.0, zoom=1.25, cx=1030, cy=2150, speed=0.8)],
             els=[SCRIM_TOP, dict(type="title", at="@Catalogue", text="Catalogue ou sur mesure ?", y=420, size=96, italic=True, color=GOLD, push=True)]),
        dict(text="Consultation gratuite avec Rayane, à Montréal ou en vidéo : lien en bio.",
             shots=[dict(clip="b1617419", start=0.0, zoom=1.15, speed=0.6, w=0.6), dict(clip="u:C041.mov", start=6.0, zoom=1.25, cx=1000, cy=1950, speed=0.8, w=1.6)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_diana_catalog_en_v1",
    texts=[
        "The most *famous* engagement ring in the world? Anyone could buy it.",
        "In {1981=nineteen eighty-one}, Diana picked her ring… from a London jeweler's *catalog*.",
        "A twelve-carat oval sapphire, surrounded by fourteen *diamonds*.",
        "Not a one-of-a-kind piece: any customer could order the *same* one.",
        "In {2010=twenty ten}, her son gave it to Kate. Same ring, new *story*.",
        "The most famous… but a *catalog* ring.",
        "Yours won't be in *any* catalog: Rayane designs it in 3D, just for you.",
        "Catalog, or *custom*? Tell us in the comments.",
        "Free consultation with Rayane, in Montreal or by video: link in bio.",
    ],
    swap={"L'HISTOIRE": "THE STORY", "UN CATALOGUE": "A CATALOG", "@catalogue": "@catalog",
          "SAPHIR 12 CT · 14 DIAMANTS": "12 CT SAPPHIRE · 14 DIAMONDS", "@saphir": "@sapphire",
          "@donne": "@gave", "AUCUN CATALOGUE": "NO CATALOG", "@aucun": "@any",
          "Catalogue ou sur mesure ?": "Catalog or custom?", "@Catalogue": "@Catalog",
          "@Consultation": "@Free", "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio",
          "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
