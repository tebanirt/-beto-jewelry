# Actualité, moyen (~35 s) : près de 9 couples sur 10 modifient ou dessinent leur bague.
# Source : The Knot, Real Weddings Study 2026 (plus de 10 000 couples des États-Unis mariés en 2025), résumé par
# Rapaport le 19 févr. 2026 (FAITS.md) : « près de 90 % des couples ont modifié ou dessiné leur bague sur mesure ».
# Toujours « aux États-Unis ». Faits de Beto (brief §6) : design 3D en 48 h, révisions incluses.
# Leçon du 13 déc. 2026 (lecons, video) : le jumeau anglais ouvre sur un autre plan et une autre musique (EN.first_shots).
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_sur_mesure_90_v1",
    voice="pocket:estelle",
    music="485", music_vol=0.22,
    gap=0.2, tail=2.4,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Neuf couples sur *dix* ne prennent pas la bague telle quelle.",
             shots=[dict(clip="u:N1078916.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[SCRIM_TOP, dict(type="kicker", text="L'ACTUALITÉ", y=250, size=34, ls=8),
                  dict(type="title", text="9 sur 10", y=440, size=150, italic=True, color=GOLD, push=True)]),
        dict(text="Selon The Knot, près de {90=quatre-vingt-dix} pour cent des couples mariés en {2025=deux mille vingt-cinq}, aux États-Unis, ont modifié leur bague, ou l'ont fait dessiner sur mesure.",
             shots=[dict(clip="u:N1083212.mov", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1079341.mov", start=0.0, zoom=1.15, speed=0.8, w=1),
                    dict(clip="u:N1083415.mov", start=1.0, zoom=1.15, speed=0.8, w=1)],
             els=[SCRIM_TOP, dict(type="title", text="90 %", y=440, size=170, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@Knot", text="THE KNOT 2026 · ÉTATS-UNIS", y=640, size=34)]),
        dict(text="Une pierre un peu plus grosse. Un anneau plus fin. Un détail caché, juste pour *elle*.",
             shots=[dict(clip="u:C074.mov", start=3.0, zoom=1.3, cx=1000, cy=2050, speed=0.8, w=1),
                    dict(clip="u:C067.mov", start=1.0, zoom=1.25, cx=1040, cy=2050, speed=0.8, w=1)]),
        dict(text="Chez {Beto=Béto}, c'est là qu'on commence : ton design en {3D=trois D} en {48=quarante-huit} heures, révisions incluses.",
             shots=[dict(clip="u:N1080839.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@design", text="DESIGN 3D · 48 H", y=330, size=40)]),
        dict(text="Toi, tu changerais quoi à la bague de tes rêves ? Dis-le en *commentaire*.",
             shots=[dict(clip="u:C056.mov", start=2.0, zoom=1.25, cx=1000, cy=2050, speed=0.8)]),
        dict(text="Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:C072.mov", start=2.0, zoom=1.2, cx=1040, cy=2100, speed=0.8)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_custom_90_en_v1",
    music="289",
    first_shots=[dict(clip="u:N1080295.mov", start=0.0, zoom=1.15, speed=0.8)],
    texts=[
        "Nine couples out of *ten* don't take the ring as it is.",
        "According to The Knot, almost {90=ninety} percent of couples married in {2025=twenty twenty-five}, in the US, changed their ring, or had it custom designed.",
        "A slightly bigger stone. A thinner band. A hidden detail, just for *her*.",
        "At {Beto=Bay-toe}, that's where we start: your {3D=three D} design in {48=forty-eight} hours, revisions included.",
        "What would you change on your dream ring? Tell us in the *comments*.",
        "Free consultation with Rayane, link in bio.",
    ],
    swap={"L'ACTUALITÉ": "THE NEWS", "9 sur 10": "9 out of 10", "90 %": "90%", "THE KNOT 2026 · ÉTATS-UNIS": "THE KNOT 2026 · USA",
          "DESIGN 3D · 48 H": "3D DESIGN · 48 H", "@design": "@design", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
