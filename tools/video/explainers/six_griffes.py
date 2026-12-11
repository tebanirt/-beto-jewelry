# Explainer court (~30 s) : pourquoi six griffes ? Style « documentaire ».
# Faits (IDEES_EXPLICATIVES.md, 8 déc. 2026) : en 1886, un joaillier de New York présente un solitaire à 6 griffes qui lève le
# diamant au-dessus de l'anneau (press.tiffany.com) ; avant, le serti clos était courant ; lever la pierre laisse
# entrer plus de lumière ; 6 griffes tiennent par plus de points, 4 montrent un peu plus la pierre.
# Aucune bague ni logo Tiffany à l'écran : seulement nos pièces.
# Bague montrée : solitaire rond à 6 griffes de Beto, diamant rose vif de laboratoire de 3 carats (C072, C073 ;
# fiche CRM du 4 nov., déjà dans la pub AD_fetes_rose). Établi : N1110865 (monture à griffes, gants noirs).
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

C72 = "u:C072.mov"
C73 = "u:C073.mov"

SCRIPT = dict(
    name="X_six_griffes_v1",
    voice="pocket:estelle",
    music="432", music_vol=0.26,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Pourquoi tant de bagues ont *six* griffes ?",
             shots=[dict(clip=C72, start=0.0, zoom=2.0, cx=1080, cy=1980, speed=0.8)],
             els=[dict(type="kicker", text="LES SIX GRIFFES", y=250, size=34, ls=8)]),
        dict(text="En {1886=mille huit cent quatre-vingt-six}, un joaillier de New York présente un solitaire à six griffes qui *lève* le diamant au-dessus de l'anneau.",
             shots=[dict(clip=C73, start=0.5, zoom=1.25, cx=1080, cy=1690, speed=0.8)],
             els=[{"type": "year", "from": 1860, "to": 1886, "y": 420, "size": 150}]),
        dict(text="Avant, la pierre était souvent entourée de métal. Levée, elle laisse entrer plus de *lumière*.",
             shots=[dict(clip="u:N1110865.mov", start=0.0, zoom=1.2, w=1), dict(clip=C72, start=5.0, zoom=1.8, cx=1080, cy=1980, speed=0.7, w=1)]),
        dict(text="Six griffes la tiennent par plus de points. Quatre en montrent un peu plus. À toi de *choisir*.",
             shots=[dict(clip=C72, start=8.0, zoom=1.3, cx=1080, cy=1850, speed=0.8)],
             els=[dict(type="chip", at="@Six", text="6 GRIFFES : PLUS DE MAINTIEN", y=330, size=36),
                  dict(type="chip", at="@Quatre", text="4 GRIFFES : PLUS DE PIERRE", y=410, size=36)]),
        dict(text="Celle-ci : un diamant rose de laboratoire de {3=trois} carats, sur six griffes, faite sur mesure à Montréal.",
             shots=[dict(clip=C73, start=3.0, zoom=1.6, cx=1080, cy=1400, speed=0.8)],
             els=[dict(type="flash", at="@Celle", dur=0.45, color="#fff8e8"),
                  dict(type="title", at="@carats", text="3 carats", y=330, size=150, italic=True, color="#d8b46a", push=True)]),
        dict(text="Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane.",
             shots=[dict(clip="b1620314", start=0.0, speed=0.8, slowmo=True, w=0.75), dict(clip="b1632098", start=0.8, speed=0.7, w=1),
                    dict(clip="u:N1113049.mov", start=5.0, zoom=1.2, speed=0.8, w=1.2)],
             els=[dict(type="scrim", at="@book", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@book", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin (Rayane, 11 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_six_prongs_en_v1",
    texts=[
        "Why do so many rings have *six* prongs?",
        "In {1886=eighteen eighty-six}, a New York jeweler introduced a six-prong solitaire that *lifts* the diamond above the band.",
        "Before that, the stone was often surrounded by metal. Lifted up, it lets in more *light*.",
        "Six prongs hold it at more points. Four show a little more stone. Your *call*.",
        "This one: a pink lab-grown diamond of {3=three} carats, on six prongs, custom made in Montreal.",
        "If you want a custom ring, stop waiting: book your free consultation with Rayane today.",
    ],
    swap={"LES SIX GRIFFES": "THE SIX PRONGS",
          "6 GRIFFES : PLUS DE MAINTIEN": "6 PRONGS: MORE GRIP", "@Six": "@Six",
          "4 GRIFFES : PLUS DE PIERRE": "4 PRONGS: MORE STONE", "@Quatre": "@Four",
          "@Celle": "@This", "@carats": "@carats",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
