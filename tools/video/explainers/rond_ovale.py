# Duel, court (~24 s) : rond ou ovale. Source : The Knot, Real Weddings Study 2026 (États-Unis, couples mariés en 2025),
# via Rapaport (19 févr. 2026) : rond 26 %, ovale 25 % ; émeraude, princesse, poire et marquise : 8 % chacune.
# Bagues de Beto : ovale (C077, C074), solitaire rond en écrin (N1086224), pierre carrée en or jaune (N1086738),
# marquises (C068, C041). Sondage en commentaire.
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])

SCRIPT = dict(
    name="X_rond_ovale_v1",
    voice="pocket:estelle",
    music="864", music_vol=0.24,
    gap=0.2, tail=2.4,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Rond ou *ovale* ? Le match est plus serré que tu penses.",
             shots=[dict(clip="u:C077.mov", start=4.0, zoom=1.3, cx=1000, cy=2050, speed=0.8)],
             els=[dict(type="kicker", text="LE DUEL", y=250, size=34, ls=8)]),
        dict(text="Selon The Knot, en {2025=deux mille vingt-cinq}, le rond fait {26=vingt-six} pour cent. L'ovale, {25=vingt-cinq}.",
             shots=[dict(clip="u:N1086224.mov", start=0.0, zoom=1.2, speed=0.8, w=1), dict(clip="u:C074.mov", start=1.0, zoom=1.25, cx=1000, cy=2050, speed=0.8, w=1)],
             els=[dict(type="chip", at="@rond", text="ROND : 26 %", y=330, size=40),
                  dict(type="chip", at="@L'ovale", text="OVALE : 25 %", y=420, size=40)]),
        dict(text="Juste derrière : émeraude, princesse, poire et *marquise*, à huit pour cent chacune.",
             shots=[dict(clip="u:N1086738.mov", start=0.5, zoom=1.2, speed=0.8, w=1), dict(clip="u:C068.mov", start=4.0, zoom=1.15, cx=1000, cy=1960, speed=0.8, w=1.2)],
             els=[dict(type="chip", at="@huit", text="4 FORMES À 8 %", y=330, size=40)]),
        dict(text="Mais une marquise bien faite… elle ne passe pas *inaperçue*.",
             shots=[dict(clip="u:C041.mov", start=12.0, zoom=1.3, cx=1000, cy=1950, speed=0.7)]),
        dict(text="Toi, c'est quelle forme ? Écris-la en *commentaire*.",
             shots=[dict(clip="u:C056.mov", start=2.0, zoom=1.25, cx=1030, cy=2150, speed=0.8)],
             els=[dict(type="chip", at="@Écris-la", text="ROND · OVALE · MARQUISE · … ?", y=330, size=38)]),
        dict(text="Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:C067.mov", start=2.0, zoom=1.2, cx=1080, cy=2150, speed=0.8)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_round_oval_en_v1",
    texts=[
        "Round or *oval*? It's closer than you think.",
        "According to The Knot, in {2025=twenty twenty-five}, round took {26=twenty-six} percent. Oval, {25=twenty-five}.",
        "Right behind: emerald, princess, pear and *marquise*, at eight percent each.",
        "But a well-made marquise… never goes *unnoticed*.",
        "So, what's your shape? Drop it in the *comments*.",
        "Free consultation with Rayane, link in bio.",
    ],
    swap={"LE DUEL": "THE DUEL", "ROND : 26 %": "ROUND: 26%", "@rond": "@round", "OVALE : 25 %": "OVAL: 25%", "@L'ovale": "@Oval",
          "4 FORMES À 8 %": "4 SHAPES AT 8%", "@huit": "@eight", "ROND · OVALE · MARQUISE · … ?": "ROUND · OVAL · MARQUISE · …?",
          "@Écris-la": "@Drop", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
