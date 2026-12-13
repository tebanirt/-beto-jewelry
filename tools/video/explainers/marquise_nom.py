# Éducatif, court (~24 s) : pourquoi on l'appelle « marquise ». Variante du format de la cathédrale (X_cath_v4_estelle,
# 59,8 % de saut et 5 s regardées, le meilleur des voix IA) : l'histoire d'un nom, une seule chose changée (le sujet).
# Fait (FAITS.md, GIA) : légende de Louis XV et de la marquise de Pompadour, vers 1740 ; le GIA la présente comme une
# légende : toujours « on raconte que ». Bagues : marquises C068 et C067 (or jaune, jonc pavé), C041 (B.), C056 (J.), fin sur C074 ;
# aucun carat, métal ni prix dit. Jamais C079 à C082 (marquise de 3 ct à anneau européen, accord du client à confirmer).
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_marquise_nom_v1",
    voice="pocket:estelle",
    music="477", music_vol=0.24,
    gap=0.2, tail=2.4,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Pourquoi on l'appelle *marquise* ?", pause=1.2,  # accroche lisible au moins 2,5 s (brief §10)
             shots=[dict(clip="u:C068.mov", start=6.0, zoom=1.25, cx=1040, cy=2050, speed=0.8)],
             els=[dict(type="kicker", text="LE NOM DE TA BAGUE", y=250, size=34, ls=8)]),
        dict(text="On raconte que Louis {XV=quinze} l'aurait fait tailler vers {1740=dix-sept cent quarante}, pour la marquise de *Pompadour*.",
             shots=[dict(clip="u:C041.mov", start=8.0, zoom=1.3, cx=1000, cy=1950, speed=0.8)],
             els=[dict(type="chip", at="@Louis", text="VERS 1740", y=330, size=40)]),  # pas de grand titre : la pierre monte haut dans ce plan
        dict(text="Le {GIA=G, I, A} parle d'une légende. Mais le nom, lui, est *resté*.",
             shots=[dict(clip="u:C056.mov", start=3.0, zoom=1.25, cx=1000, cy=2050, speed=0.8)],
             els=[dict(type="chip", at="@légende", text="UNE LÉGENDE (GIA)", y=330, size=40)]),
        dict(text="Longue, fine, pointue aux deux bouts : c'est la forme qu'on reconnaît de *loin*.",
             shots=[dict(clip="u:C067.mov", start=2.0, zoom=1.3, cx=1040, cy=2050, speed=0.8)]),
        dict(text="Team marquise ? Écris *oui* en commentaire.",
             shots=[dict(clip="u:C056.mov", start=7.0, zoom=1.25, cx=1000, cy=2050, speed=0.8)],
             els=[dict(type="chip", at="@Écris", text="TEAM MARQUISE ?", y=330, size=40)]),
        dict(text="Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:C074.mov", start=16.0, zoom=1.2, cx=1000, cy=2050, speed=0.8)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_marquise_name_en_v1",
    music="866",
    first_shots=[dict(clip="u:C041.mov", start=1.0, zoom=1.3, cx=1000, cy=1950, speed=0.8)],  # pas C067 : même bague que la 1re image FR (C068)
    texts=[
        "Why is it called a *marquise*?",
        "Legend has it that Louis {XV=the fifteenth} had it cut around {1740=seventeen forty}, for the Marquise de *Pompadour*.",
        "The {GIA=G, I, A} calls it a legend. But the name *stuck*.",
        "Long, slim, pointed at both ends: it's the shape you spot from across the *room*.",
        "Team marquise? Type *yes* in the comments.",
        "Free consultation with Rayane, link in bio.",
    ],
    swap={"LE NOM DE TA BAGUE": "THE NAME OF YOUR RING", "VERS 1740": "AROUND 1740", "@Louis": "@Louis", "UNE LÉGENDE (GIA)": "A LEGEND (GIA)", "@légende": "@legend",
          "TEAM MARQUISE ?": "TEAM MARQUISE?", "@Écris": "@Type", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
