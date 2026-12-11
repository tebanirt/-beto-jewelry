# Débat (~45 s) : « une bague simple en 2026, c'est presque une insulte ? » (idée de Rayane, 11 déc. 2026).
# Option 1 (petite pierre, monture de catalogue) = texte sur fond sombre : jamais une bague de Beto présentée comme « nulle ».
# Option 2 = vraies pièces de Beto : la bague de J. (C056 : tête florale, pierres sur l'anneau, pierre rose cachée vers 10 s),
# la bague de B. (C041 : pierre rouge cachée visible au début). Révélation : le « solitaire tout simple » (C074, C077) cache
# un halo et une petite pierre verte dans l'anneau (banque_plans). Gravure et pierres de naissance : offertes (brief §3bis, §5).
# Fait : près de 9 couples sur 10 ont modifié ou dessiné leur bague sur mesure (The Knot, Real Weddings Study 2026,
# couples des États-Unis mariés en 2025 ; Rapaport, 19 févr. 2026). Aucun concurrent nommé.
GOLD = "#d8b46a"
END = dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_simple_ou_travaillee_v1",
    voice="pocket:estelle",
    music="1176", music_vol=0.22,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Certains disent qu'en {2026=deux mille vingt-six}, une bague *simple*, c'est presque une insulte.",
             shots=[dict(clip="u:C074.mov", start=0.3, zoom=1.25, cx=1000, cy=2050, speed=0.8)],
             els=[dict(type="kicker", text="LE DÉBAT", y=250, size=34, ls=8)]),
        dict(text="Option un : une petite pierre, une monture de *catalogue*, la même que tout le monde.",
             shots=[dict(clip="img:fond_sombre.png", fx=["kenburns"])],
             els=[dict(type="title", text="OPTION 1", y=620, size=130, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@petite", text="PETITE PIERRE · MONTURE DE CATALOGUE", y=820, size=34)]),
        dict(text="Option deux : une tête *florale*, des pierres sur l'anneau…",
             shots=[dict(clip="u:C056.mov", start=0.3, zoom=1.25, cx=1030, cy=2150, speed=0.8)],
             els=[SCRIM_TOP, dict(type="title", text="OPTION 2", y=420, size=130, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@florale", text="TÊTE FLORALE", y=620, size=38)]),
        dict(text="…et une pierre *cachée* sous la tête, que personne ne voit. Sauf elle.",
             shots=[dict(clip="u:C056.mov", start=7.8, zoom=1.35, cx=1030, cy=2150, speed=0.65)],
             els=[dict(type="chip", at="@cachée", text="PIERRE CACHÉE", y=330, size=38)]),
        dict(text="Ajoute une *gravure* à l'intérieur, ou vos pierres de naissance, cachées dans la monture.",
             shots=[dict(clip="u:C041.mov", start=0.0, zoom=1.3, cx=990, cy=1950, speed=0.8)],
             els=[dict(type="chip", at="@gravure", text="GRAVURE", y=330, size=38),
                  dict(type="chip", at="@naissance", text="PIERRES DE NAISSANCE", y=420, size=38)]),
        dict(text="Et ce solitaire tout simple ? Regarde de plus *près*.",
             shots=[dict(clip="u:C074.mov", start=6.0, zoom=1.2, cx=1000, cy=2050, speed=0.8)]),
        dict(text="Un halo caché sous la pierre, et une petite pierre verte dans l'*anneau*.",
             shots=[dict(clip="u:C077.mov", start=0.5, zoom=1.35, cx=1000, cy=2050, speed=0.75)],
             els=[dict(type="chip", at="@halo", text="HALO CACHÉ", y=330, size=38),
                  dict(type="chip", at="@verte", text="PIERRE CACHÉE", y=420, size=38)]),
        dict(text="Aux États-Unis, presque neuf couples sur dix ont modifié ou dessiné leur bague sur mesure, selon The *Knot*.",
             shots=[dict(clip="u:N1080839.mov", start=0.5, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@neuf", text="9 SUR 10 · THE KNOT 2026", y=330, size=38)]),
        dict(text="Alors toi : simple, ou travaillée ? Écris *un* ou *deux* en commentaire.",
             shots=[dict(clip="u:C068.mov", start=2.0, zoom=1.15, cx=1000, cy=1960, speed=0.8)],
             els=[SCRIM_TOP, dict(type="title", at="@Écris", text="1 ou 2 ?", y=420, size=150, italic=True, color=GOLD, push=True)]),
        dict(text="Et si tu veux la tienne sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="b1632098", start=0.8, speed=0.7, w=1), dict(clip="u:C067.mov", start=0.5, zoom=1.2, cx=1080, cy=2150, speed=0.8, w=1.2)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_plain_or_detailed_en_v1",
    texts=[
        "Some people say that in {2026=twenty twenty-six}, a *plain* ring is almost an insult.",
        "Option one: a small stone, a *catalog* setting, the same as everyone else's.",
        "Option two: a *floral* head, stones along the band…",
        "…and a *hidden* stone under the head that nobody sees. Except her.",
        "Add an *engraving* inside, or your birthstones, hidden in the setting.",
        "And this plain solitaire? Take a *closer* look.",
        "A hidden halo under the stone, and a tiny green stone in the *band*.",
        "In the US, almost nine couples in ten customized or designed their ring, according to The *Knot*.",
        "So you: plain, or detailed? Comment *one* or *two*.",
        "And if you want yours custom made: free consultation with Rayane, link in bio.",
    ],
    swap={"LE DÉBAT": "THE DEBATE", "PETITE PIERRE · MONTURE DE CATALOGUE": "SMALL STONE · CATALOG SETTING", "@petite": "@small",
          "TÊTE FLORALE": "FLORAL HEAD", "@florale": "@floral", "PIERRE CACHÉE": "HIDDEN STONE", "@cachée": "@hidden",
          "GRAVURE": "ENGRAVING", "@gravure": "@engraving", "PIERRES DE NAISSANCE": "BIRTHSTONES", "@naissance": "@birthstones",
          "HALO CACHÉ": "HIDDEN HALO", "@verte": "@green", "9 SUR 10 · THE KNOT 2026": "9 IN 10 · THE KNOT 2026", "@neuf": "@nine",
          "1 ou 2 ?": "1 or 2?", "@Écris": "@Comment",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
