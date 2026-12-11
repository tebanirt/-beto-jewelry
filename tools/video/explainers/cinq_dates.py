# Explainer long (~65 s) : la bague de fiançailles en cinq dates. Style « documentaire ».
# Faits (IDEES_EXPLICATIVES.md, 8 au 10 déc. 2026) :
# - 1477 : Maximilien d'Autriche se fiance à Marie de Bourgogne et lui offre une bague sertie de diamants ; plus ancienne
#   bague de fiançailles en diamant avec une trace écrite (GIA, Sotheby's). Le « M » est une histoire racontée (Skyjems).
# - 1886 : un joaillier de New York présente un solitaire à 6 griffes qui lève la pierre (press.tiffany.com).
# - 1947 : Frances Gerety (N.W. Ayer) écrit « A diamond is forever » pour De Beers (Sotheby's, Wikipédia, WARC).
# - 1953 : le GIA lance l'échelle de couleur D à Z (GIA).
# - Aujourd'hui : naturel ou laboratoire, sans jugement ; chaque bague de Beto est dessinée pour une seule personne (FAITS.md).
# Aucun portrait, aucune bague d'une autre maison : seulement nos plans.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

C72 = "u:C072.mov"

SCRIPT = dict(
    name="X_cinq_dates_v1",
    voice="pocket:estelle",
    music="399", music_vol=0.24,
    gap=0.24, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="La bague de fiançailles, en *cinq* dates. La dernière, c'est toi.",
             shots=[dict(clip="u:N1110865.mov", start=0.0, zoom=1.2)],
             els=[dict(type="kicker", text="L'HISTOIRE DE TA BAGUE", y=250, size=34, ls=8)]),
        dict(text="{1477=Quatorze cent soixante-dix-sept}. Maximilien d'Autriche se fiance à Marie de Bourgogne, et lui offre une bague sertie de *diamants*.",
             shots=[dict(clip="u:N1104119.mov", start=0.0, zoom=1.15, w=1), dict(clip="u:N1104605.mov", start=0.0, zoom=1.2, w=1)],
             els=[dict(type="title", text="1477", y=420, size=170, italic=True, color="#d8b46a", push=True)]),
        dict(text="C'est la plus ancienne bague de fiançailles en diamant dont on a une trace écrite. On raconte même que les pierres dessinaient un *M*, pour Marie.",
             shots=[dict(clip="u:N1085654.mov", start=0.0, zoom=1.3, speed=0.6, w=1), dict(clip="u:N1086069.mov", start=0.0, zoom=1.3, speed=0.7, w=1)]),
        dict(text="{1886=Mille huit cent quatre-vingt-six}. Un joaillier de New York présente un solitaire à six griffes qui lève la pierre au-dessus de l'anneau. Plus de *lumière*.",
             shots=[dict(clip=C72, start=0.0, zoom=1.6, cx=1080, cy=1950, speed=0.8, w=1), dict(clip="u:C073.mov", start=1.0, zoom=1.25, cx=1080, cy=1690, speed=0.8, w=1)],
             els=[dict(type="title", text="1886", y=420, size=170, italic=True, color="#d8b46a", push=True)]),
        dict(text="{1947=Mille neuf cent quarante-sept}. Une rédactrice, Frances Gerety, écrit quatre mots pour l'industrie du diamant : un diamant est *éternel*.",
             shots=[dict(clip="b1620766", start=0.0, speed=0.5, w=1), dict(clip="b1621163", start=0.0, speed=0.5, w=1), dict(clip="b1625121", start=0.0, speed=0.6, w=1)],
             els=[dict(type="title", text="1947", y=420, size=170, italic=True, color="#d8b46a", push=True),
                  dict(type="chip", at="@quatre", text="« A DIAMOND IS FOREVER »", y=620, size=38)]),
        dict(text="{1953=Mille neuf cent cinquante-trois}. Le {GIA=G I A} crée l'échelle de couleur, de D à Z. Enfin, deux pierres se comparent avec les mêmes *lettres*.",
             shots=[dict(clip="u:N1086224.mov", start=0.0, zoom=1.3, speed=0.6, w=1), dict(clip="u:N1085899.mov", start=0.0, zoom=1.3, speed=0.6, w=1)],
             els=[dict(type="title", text="1953", y=420, size=170, italic=True, color="#d8b46a", push=True)]),
        dict(text="Aujourd'hui. Diamant naturel ou de laboratoire, c'est *toi* qui choisis. Et ta bague peut être dessinée pour une seule personne.",
             shots=[dict(clip="u:N1080839.mov", start=0.5, w=1), dict(clip="u:N1079929.mov", start=0.0, w=1)],
             els=[dict(type="title", text="Aujourd'hui", y=420, size=130, italic=True, color="#d8b46a", push=True)]),
        dict(text="Chez {Beto=Béto}, on la dessine en {3D=trois D} avec toi, puis elle est finie à la main, à l'établi.",
             shots=[dict(clip="u:N1113049.mov", start=1.0, w=1), dict(clip=C72, start=4.0, zoom=1.3, cx=1080, cy=1850, speed=0.8, w=1)]),
        dict(text="Garde cette vidéo pour le jour où tu feras ta *demande*.",
             shots=[dict(clip="u:N1086069.mov", start=1.0, zoom=1.4, speed=0.7)]),
        dict(text="Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane.",
             shots=[dict(clip="b1620314", start=0.0, speed=0.8, slowmo=True, w=0.75), dict(clip="b1632098", start=0.8, speed=0.7, w=1),
                    dict(clip="u:N1080839.mov", start=4.5, zoom=1.15, speed=0.8, w=1.2)],
             els=[dict(type="scrim", at="@book", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@book", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.55, amt=0.05), dict(type="frame")]

# English twin (Rayane, 11 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_five_dates_en_v1",
    texts=[
        "The engagement ring, in *five* dates. The last one is you.",
        "{1477=Fourteen seventy-seven}. Maximilian of Austria gets engaged to Mary of Burgundy, and gives her a ring set with *diamonds*.",
        "It's the oldest diamond engagement ring with a written record. Legend even says the stones formed an *M*, for Mary.",
        "{1886=Eighteen eighty-six}. A New York jeweler introduces a six-prong solitaire that lifts the stone above the band. More *light*.",
        "{1947=Nineteen forty-seven}. A copywriter, Frances Gerety, writes four words for the diamond industry: a diamond is *forever*.",
        "{1953=Nineteen fifty-three}. The {GIA=G I A} creates the color scale, from D to Z. At last, two stones compare with the same *letters*.",
        "Today. Natural or lab-grown diamond, *you* choose. And your ring can be designed for one person only.",
        "At {Beto=Bay-toe}, we design it in {3D=three D} with you, then it's finished by hand at the bench.",
        "Save this video for the day you *propose*.",
        "If you want a custom ring, stop waiting: book your free consultation with Rayane today.",
    ],
    swap={"L'HISTOIRE DE TA BAGUE": "THE STORY OF YOUR RING",
          "« A DIAMOND IS FOREVER »": "“A DIAMOND IS FOREVER”", "@quatre": "@four",
          "Aujourd'hui": "Today",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
