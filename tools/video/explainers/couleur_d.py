# Explainer: pourquoi la meilleure couleur d'un diamant est D, et pas A. Style « éditorial ». Format moyen (~38 s).
# Faits (IDEES_EXPLICATIVES.md, 9 déc. 2026, sources GIA) : avant les années 1950, A, AA, AAA ou des mots ;
# le GIA lance l'échelle D à Z en 1953 ; selon le GIA, ses créateurs voulaient repartir à zéro, sans lien avec
# les anciens systèmes ; D à F incolore, G à J presque incolore, puis la pierre tire vers le jaune.
# Chez Beto : couleur E, pureté VVS2, certificat IGI dès 1 carat (FAITS.md). Aucun logo GIA ou IGI à l'écran.
# Plans : N1085654, N1085899, N1086069 et N1086224 (solitaires dans l'écrin), F1620766 et F1621163 (coffret de diamants),
# fin sur Rayane (F1620314, début seulement) et une bague pavée (F1632098). N1087307 écarté : la bague est enfilée sur un doigt du gant noir.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

SCRIPT = dict(
    name="X_couleur_d_v1",
    voice="pocket:estelle",
    music="866", music_vol=0.26,
    gap=0.22, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Jost", capWeight=600, capSize=62),
    lines=[
        dict(text="Pour un diamant, la meilleure couleur, ce n'est pas *A*. C'est *D*.",
             shots=[dict(clip="u:N1085654.mov", start=0.0, zoom=1.25, speed=0.8)],
             els=[dict(type="kicker", text="LA COULEUR D'UN DIAMANT", y=250, size=34, ls=8),
                  dict(type="title", at="@C'est", text="D", y=420, size=260, italic=True, color="#d8b46a", push=True)]),
        dict(text="Avant les années {1950=mille neuf cent cinquante}, chacun notait à sa façon : A, {AA=double A}, {AAA=triple A}…",
             shots=[dict(clip="b1620766", start=0.0, speed=0.6, w=1), dict(clip="b1621163", start=0.0, speed=0.55, w=1)],
             els=[dict(type="chip", at="@façon", text="A · AA · AAA", y=330, size=40)]),
        dict(text="Un vrai *casse-tête* pour comparer deux pierres.",
             shots=[dict(clip="b1626012", start=0.3, speed=0.8)]),
        dict(text="En {1953=mille neuf cent cinquante-trois}, le {GIA=G, I, A} crée une nouvelle échelle : de *D* à *Z*.",
             shots=[dict(clip="u:N1086224.mov", start=0.0, zoom=1.3, speed=0.7)],
             els=[{"type": "year", "from": 1940, "to": 1953, "y": 420, "size": 150}]),
        dict(text="Pourquoi D ? Selon le {GIA=G, I, A}, pour repartir à *zéro*, sans aucun lien avec les anciennes notes.",
             shots=[dict(clip="b1625121", start=0.0, speed=0.55, w=1), dict(clip="u:N1113049.mov", start=1.0, zoom=1.2, w=1)]),
        dict(text="De D à F : *incolore*. De G à J : presque incolore. Plus loin, la pierre tire vers le jaune.",
             shots=[dict(clip="b1620766", start=0.3, speed=0.6, w=1), dict(clip="u:N1086224.mov", start=0.5, zoom=1.45, speed=0.7, w=1)],
             els=[dict(type="chip", at="@incolore", text="D · E · F : INCOLORE", y=330, size=36),
                  dict(type="chip", at="@presque", text="G À J : PRESQUE INCOLORE", y=410, size=36)]),
        dict(text="Chez {Beto=Béto}, nos diamants de laboratoire sont en couleur *E*, avec un certificat {IGI=I, G, I} dès un carat.",
             shots=[dict(clip="b1656960", start=0.0, speed=0.6, w=1), dict(clip="u:N1104605.mov", start=0.5, zoom=1.2, w=1)],
             els=[dict(type="chip", at="@couleur", text="E · VVS2 · CERTIFICAT IGI", y=330, size=38)]),
        dict(text="Envoie ça à quelqu'un qui croit encore que A, c'est le *meilleur*.",
             shots=[dict(clip="u:N1086069.mov", start=0.0, zoom=1.3, speed=0.8)]),
        dict(text="Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane.",
             shots=[dict(clip="b1620314", start=0.0, speed=0.8, slowmo=True, w=0.75), dict(clip="b1632098", start=0.8, speed=0.7, w=1),
                    dict(clip="u:C068.mov", start=5.5, zoom=1.15, cx=1000, cy=1960, speed=0.8, w=1.2)],
             els=[dict(type="scrim", at="@book", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@book", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.45, amt=0.035), dict(type="frame")]

# English twin (Rayane, 11 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_color_d_en_v1",
    texts=[
        "For a diamond, the best color isn't *A*. It's *D*.",
        "Before the {1950s=nineteen fifties}, everyone graded their own way: A, {AA=double A}, {AAA=triple A}…",
        "A real *headache* when comparing two stones.",
        "In {1953=nineteen fifty-three}, the {GIA=G, I, A} created a new scale: from *D* to *Z*.",
        "Why D? According to the {GIA=G, I, A}, to start from *scratch*, with no link to the old grades.",
        "D to F: *colorless*. G to J: near colorless. Further down, the stone turns yellowish.",
        "At {Beto=Bay-toe}, our lab-grown diamonds are *E* color, with an {IGI=I, G, I} certificate from one carat.",
        "Send this to someone who still thinks A is the *best*.",
        "If you want a custom ring, stop waiting: book your free consultation with Rayane today.",
    ],
    swap={"LA COULEUR D'UN DIAMANT": "DIAMOND COLOR", "@C'est": "@It's", "@façon": "@way",
          "D · E · F : INCOLORE": "D · E · F: COLORLESS", "@incolore": "@colorless",
          "G À J : PRESQUE INCOLORE": "G TO J: NEAR COLORLESS", "@presque": "@near",
          "E · VVS2 · CERTIFICAT IGI": "E · VVS2 · IGI CERTIFIED", "@couleur": "@color",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
