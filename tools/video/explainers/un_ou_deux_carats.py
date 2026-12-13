# Débat, court (~25 s) : un carat ou deux ? Question fermée « 1 ou 2 ».
# Source : The Knot, Real Weddings Study 2026 (couples des États-Unis mariés en 2025), via Rapaport (19 févr. 2026) :
# pierre moyenne de 1,9 ct, contre 1,7 ct pour les couples mariés en 2024 (FAITS.md). Toujours « aux États-Unis ».
# Fait de Beto (brief §5) : toute pierre de 1 carat et plus vient avec son certificat IGI.
# Aucun carat dit pour les bagues montrées. « Plus gros » sur C073 (3 ct), « plus petite, monture plus travaillée » sur C041
# (2 ct, anneau torsadé serti). La question « 1 ou 2 ? » finit sur un plan CAD, jamais sur C074 à C084 (carat à confirmer). Aucun prix.
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])

SCRIPT = dict(
    name="X_un_ou_deux_carats_v1",
    voice="pocket:estelle",
    music="470", music_vol=0.24,
    gap=0.2, tail=2.4,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Un carat ou *deux* ? Choisis avant la fin.",
             shots=[dict(clip="u:N1086069.mov", start=0.0, zoom=1.2, speed=0.8)],
             els=[dict(type="kicker", text="LE DÉBAT", y=250, size=34, ls=8),
                  dict(type="title", text="1 ou 2 ?", y=420, size=160, italic=True, color=GOLD, push=True)]),
        dict(text="Aux États-Unis, la pierre moyenne est passée de {1,7=un virgule sept} à {1,9=un virgule neuf} carat en un an, selon The Knot.",
             shots=[dict(clip="u:N1085654.mov", start=0.0, zoom=1.2, speed=0.8, w=1.6), dict(clip="u:N1086864.mov", start=0.0, zoom=1.2, speed=0.8, w=1)],
             els=[dict(type="chip", at="@passée", text="2024 : 1,7 CT", y=330, size=40),
                  dict(type="chip", at="@carat", text="2025 : 1,9 CT", y=420, size=40)]),
        dict(text="Certains disent : plus gros, c'est mieux. D'autres préfèrent une pierre plus petite et une monture plus *travaillée*.",
             shots=[dict(clip="u:C073.mov", start=1.0, zoom=1.25, cx=1040, cy=2050, speed=0.8, w=1),
                    dict(clip="u:C041.mov", start=3.0, zoom=1.3, cx=1000, cy=1950, speed=0.8, w=1)]),
        dict(text="Chez {Beto=Béto}, dès un carat, ta pierre vient avec son certificat {IGI=I, G, I}.",
             shots=[dict(clip="b1632098", start=0.4, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@certificat", text="CERTIFICAT IGI DÈS 1 CT", y=330, size=38)]),
        dict(text="Toi, c'est *un* ou *deux* ? Réponds en commentaire.",
             shots=[dict(clip="u:N1080490.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@Réponds", text="1 CARAT · 2 CARATS ?", y=330, size=40)]),
        dict(text="Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:C067.mov", start=2.5, zoom=1.2, cx=1040, cy=2100, speed=0.8)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_one_or_two_carats_en_v1",
    music="1176",
    first_shots=[dict(clip="u:N1085899.mov", start=0.0, zoom=1.2, speed=0.7)],
    texts=[
        "One carat or *two*? Pick before the end.",
        "In the US, the average stone went from {1.7=one point seven} to {1.9=one point nine} carats in one year, according to The Knot.",
        "Some say bigger is better. Others prefer a smaller stone and a more *detailed* setting.",
        "At {Beto=Bay-toe}, from one carat up, your stone comes with its {IGI=I, G, I} certificate.",
        "So, is it *one* or *two*? Answer in the comments.",
        "Free consultation with Rayane, link in bio.",
    ],
    swap={"LE DÉBAT": "THE DEBATE", "1 ou 2 ?": "1 or 2?", "2024 : 1,7 CT": "2024: 1.7 CT", "@passée": "@went",
          "2025 : 1,9 CT": "2025: 1.9 CT", "@carat": "@carats", "CERTIFICAT IGI DÈS 1 CT": "IGI CERTIFICATE FROM 1 CT", "@certificat": "@certificate",
          "1 CARAT · 2 CARATS ?": "1 CARAT · 2 CARATS?", "@Réponds": "@Answer", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
