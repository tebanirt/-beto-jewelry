# Actualité (~38 s) : 61 % des bagues de fiançailles avec une pierre de laboratoire (États-Unis).
# Source : The Knot, Real Weddings Study 2026 (plus de 10 000 couples des États-Unis mariés en 2025), via Rapaport
# (19 févr. 2026) : 61 % ; la barre des 50 % passée pour la première fois en 2024 ; labo : 2 ct en moyenne, ovale en tête ;
# naturel : 1,6 ct, rond. Canada : aucun chiffre officiel trouvé (recherche du 11 déc. 2026) ; le « 60 % au Canada »
# n'est pas sourcé, donc jamais dit. Aucun jugement entre naturel et labo (brief §6) : « c'est toi qui choisis ».
# Bague montrée sur le chiffre : la bague de B. (C041), diamant de laboratoire E VVS2 (banque_plans). Les autres plans sont neutres (CAD).
GOLD = "#d8b46a"
END = dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_labo_61_v1",
    voice="pocket:estelle",
    music="289", music_vol=0.22,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="{61=Soixante et un} pour cent. C'est la part des bagues de fiançailles avec une pierre de *laboratoire*, aux États-Unis.",
             shots=[dict(clip="u:C041.mov", start=9.0, zoom=1.3, cx=1000, cy=1950, speed=0.8)],
             els=[SCRIM_TOP, dict(type="kicker", text="L'ACTUALITÉ", y=250, size=34, ls=8),
                  dict(type="title", text="61 %", y=440, size=170, italic=True, color=GOLD, push=True)]),
        dict(text="Ça vient de l'étude The Knot {2026=deux mille vingt-six} : plus de dix mille couples mariés en {2025=deux mille vingt-cinq}.",
             shots=[dict(clip="u:N1083212.mov", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1081159.mov", start=0.0, zoom=1.15, speed=0.8, w=1)],
             els=[dict(type="chip", at="@dix", text="THE KNOT · 10 000+ COUPLES", y=330, size=38)]),
        dict(text="En {2024=deux mille vingt-quatre}, le labo venait à peine de passer la *moitié*.",
             shots=[dict(clip="u:N1080295.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@passer", text="2024 : PLUS DE 50 %", y=330, size=38)]),
        dict(text="Avec le labo : deux carats en moyenne, et l'*ovale* en tête.",
             shots=[dict(clip="u:N1080490.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@deux", text="LABO : 2 CT · OVALE", y=330, size=38)]),
        dict(text="Avec le naturel : un virgule six carat, et le *rond*.",
             shots=[dict(clip="u:N1078916.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@virgule", text="NATUREL : 1,6 CT · ROND", y=330, size=38)]),
        dict(text="Et au Canada ? On n'a trouvé aucun chiffre officiel. Alors on te pose la *question*.",
             shots=[dict(clip="u:N1104119.mov", start=0.5, zoom=1.15, speed=0.8)]),
        dict(text="*Labo* ou naturel ? Dis-le en commentaire. Chez {Beto=Béto}, on travaille les deux : c'est toi qui choisis.",
             shots=[dict(clip="u:C041.mov", start=3.0, zoom=1.25, cx=1000, cy=1950, speed=0.8)],
             els=[SCRIM_TOP, dict(type="title", at="@Labo", text="Labo ou naturel ?", y=420, size=110, italic=True, color=GOLD, push=True)]),
        dict(text="Pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:N1085654.mov", start=0.0, zoom=1.2, speed=0.8, w=1), dict(clip="u:C067.mov", start=3.0, zoom=1.2, cx=1080, cy=2150, speed=0.8, w=1.2)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_lab_61_en_v1",
    texts=[
        "{61=Sixty-one} percent. That's the share of engagement rings with a *lab-grown* center stone in the US.",
        "It's from The Knot's {2026=twenty twenty-six} study: over ten thousand couples married in {2025=twenty twenty-five}.",
        "In {2024=twenty twenty-four}, lab-grown had only just passed the *halfway* mark.",
        "Lab-grown buyers: two carats on average, with the *oval* on top.",
        "Natural buyers: one point six carats, and the *round*.",
        "And in Canada? We couldn't find any official number. So we're asking *you*.",
        "*Lab-grown* or natural? Tell us in the comments. At {Beto=Bay-toe}, we work with both: you choose.",
        "For your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"L'ACTUALITÉ": "IN THE NEWS", "61 %": "61%", "THE KNOT · 10 000+ COUPLES": "THE KNOT · 10,000+ COUPLES", "@dix": "@ten",
          "2024 : PLUS DE 50 %": "2024: OVER 50%", "@passer": "@passed", "LABO : 2 CT · OVALE": "LAB: 2 CT · OVAL", "@deux": "@two",
          "NATUREL : 1,6 CT · ROND": "NATURAL: 1.6 CT · ROUND", "@virgule": "@point",
          "Labo ou naturel ?": "Lab or natural?", "@Labo": "@Lab-grown",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
