# Débat (~34 s) : diamant blanc ou de couleur ? Question fermée à 2 choix (leçon du 10 déc. : A03 a gardé l'attention,
# mais 0 commentaire sans question fermée).
# Source du chiffre : The Knot, Real Weddings Study 2026 (couples des États-Unis mariés en 2025), via Rapaport
# (19 févr. 2026) : 83 % des bagues avec un diamant blanc (FAITS.md). Toujours « aux États-Unis ».
# Couleurs offertes par Beto en diamant de laboratoire : rose, jaune, bleu, champagne, vert (brief §3bis).
# Bagues : B. (C041, or blanc, pierre rouge cachée visible au début) ; bague rose de L. (C072/C073 : diamant de laboratoire
# rose de 3 ct, or jaune 14k, banque_plans) ; ovale C077 (pierre verte cachée : on ne dit ni la nature ni le carat des pierres
# de C074 à C084, seulement ce qui se voit). Aucun jugement : les deux choix sont beaux.
GOLD = "#d8b46a"
END = dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_blanc_ou_couleur_v1",
    voice="pocket:estelle",
    music="477", music_vol=0.22,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Diamant *blanc*… ou de couleur ?",
             shots=[dict(clip="u:C041.mov", start=0.0, zoom=1.3, cx=990, cy=1950, speed=0.8)],
             els=[SCRIM_TOP, dict(type="kicker", text="LE DÉBAT", y=250, size=34, ls=8),
                  dict(type="title", text="Blanc ou couleur ?", y=440, size=110, italic=True, color=GOLD, push=True)]),
        dict(text="Aux États-Unis, {83=quatre-vingt-trois} pour cent des bagues de fiançailles ont un diamant *blanc*, selon The Knot.",
             shots=[dict(clip="u:N1086224.mov", start=0.0, zoom=1.2, speed=0.65, w=1), dict(clip="u:N1085899.mov", start=0.0, zoom=1.2, speed=0.6, w=1)],
             els=[dict(type="chip", at="@blanc", text="83 % · DIAMANT BLANC", y=330, size=38)]),
        dict(text="Le classique. Il va avec tout, et il ne se *démode* pas.",
             shots=[dict(clip="u:C056.mov", start=2.0, zoom=1.25, cx=1030, cy=2150, speed=0.8)]),
        dict(text="Mais chez {Beto=Béto}, le diamant de laboratoire existe aussi en rose, jaune, bleu, vert ou *champagne*.",
             shots=[dict(clip="u:C072.mov", start=2.0, zoom=1.3, cx=1080, cy=1850, speed=0.8)],
             els=[dict(type="chip", at="@rose", text="ROSE · JAUNE · BLEU · VERT · CHAMPAGNE", y=330, size=34)]),
        dict(text="Celle-ci : un diamant de laboratoire *rose* de trois carats, sur or jaune.",
             shots=[dict(clip="u:C073.mov", start=1.0, zoom=1.25, cx=1080, cy=1690, speed=0.8)],
             els=[dict(type="chip", at="@rose", text="ROSE · 3 CT · OR JAUNE 14K", y=330, size=38)]),
        dict(text="Ou les deux : une pierre blanche au centre, et une petite pierre de couleur *cachée* dans l'anneau.",
             shots=[dict(clip="u:C077.mov", start=0.5, zoom=1.35, cx=1000, cy=2050, speed=0.75)],
             els=[dict(type="chip", at="@cachée", text="PIERRE CACHÉE", y=330, size=38)]),
        dict(text="Team blanc, ou team couleur ? Réponds en commentaire : *un*, ou deux.",
             shots=[dict(clip="u:C068.mov", start=4.0, zoom=1.15, cx=1000, cy=1960, speed=0.8)],
             els=[SCRIM_TOP, dict(type="title", at="@Team", text="1 ou 2 ?", y=420, size=140, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@Team", text="1 · BLANC   2 · COULEUR", y=600, size=38)]),
        dict(text="Pour dessiner la tienne : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="b1632098", start=0.8, zoom=1.15, speed=0.8, w=1), dict(clip="u:C041.mov", start=6.0, zoom=1.25, cx=1000, cy=1950, speed=0.8, w=1.2)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_white_or_color_en_v1",
    texts=[
        "A *white* diamond… or a colored one?",
        "In the US, {83=eighty-three} percent of engagement rings have a *white* diamond, according to The Knot.",
        "The classic. It goes with everything, and it never goes out of *style*.",
        "But at {Beto=Bay-toe}, lab-grown diamonds also come in pink, yellow, blue, green or *champagne*.",
        "This one: a three-carat *pink* lab-grown diamond, on yellow gold.",
        "Or both: a white stone in the center, and a small colored stone *hidden* in the band.",
        "Team white, or team color? Answer in the comments: *one*, or two.",
        "To design yours: free consultation with Rayane, link in bio.",
    ],
    swap={"LE DÉBAT": "THE DEBATE", "Blanc ou couleur ?": "White or color?", "83 % · DIAMANT BLANC": "83% · WHITE DIAMOND",
          "@blanc": "@white", "ROSE · JAUNE · BLEU · VERT · CHAMPAGNE": "PINK · YELLOW · BLUE · GREEN · CHAMPAGNE",
          "@rose": "@pink", "ROSE · 3 CT · OR JAUNE 14K": "PINK · 3 CT · 14K YELLOW GOLD",
          "PIERRE CACHÉE": "HIDDEN STONE", "@cachée": "@hidden", "1 ou 2 ?": "1 or 2?", "@Team": "@Team",
          "1 · BLANC   2 · COULEUR": "1 · WHITE   2 · COLOR",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
