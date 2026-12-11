# Tendance, court (~24 s) : l'or jaune revient. Source : The Knot, Real Weddings Study 2026 (États-Unis, couples mariés
# en 2025), via Rapaport (19 févr. 2026) : or jaune 39 %, +140 % en cinq ans ; l'or blanc continue de baisser.
# Chez Beto : 14k ou 18k, jaune, blanc ou rose (brief §6). Bagues : marquise en or jaune et jonc pavé (C067, C068, jamais
# publiées), la bague de J. (C056), B. en or blanc (C041), ovale en or jaune (C077). Aucun prix à l'écran.
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_or_jaune_v1",
    voice="pocket:estelle",
    music="434", music_vol=0.24,
    gap=0.2, tail=2.4,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="L'or blanc, c'est *fini* ? Les chiffres sont tombés.",
             shots=[dict(clip="u:C067.mov", start=0.3, zoom=1.2, cx=1080, cy=2150, speed=0.8)],
             els=[dict(type="kicker", text="TENDANCE", y=250, size=34, ls=8)]),
        dict(text="Aux États-Unis, {39=trente-neuf} pour cent des bagues de fiançailles de {2025=deux mille vingt-cinq} étaient en or *jaune*.",
             shots=[dict(clip="u:C068.mov", start=1.0, zoom=1.15, cx=1000, cy=1960, speed=0.8)],
             els=[SCRIM_TOP, dict(type="title", at="@pour", text="39 %", y=440, size=170, italic=True, color=GOLD, push=True)]),
        dict(text="C'est {140=cent quarante} pour cent de plus qu'il y a cinq ans, selon The *Knot*.",
             shots=[dict(clip="u:C056.mov", start=3.0, zoom=1.25, cx=1030, cy=2150, speed=0.8)],
             els=[dict(type="chip", at="@cinq", text="+140 % EN 5 ANS", y=330, size=40)]),
        dict(text="Pendant ce temps, l'or blanc continue de *baisser*.",
             shots=[dict(clip="u:C041.mov", start=6.0, zoom=1.25, cx=1000, cy=1950, speed=0.8)]),
        dict(text="Chez {Beto=Béto} : jaune, blanc ou rose, en {14=quatorze} ou {18=dix-huit} carats. Team jaune, ou team *blanc* ? Commente.",
             shots=[dict(clip="u:C077.mov", start=2.5, zoom=1.3, cx=1000, cy=2050, speed=0.8, w=1), dict(clip="u:C067.mov", start=3.5, zoom=1.25, cx=1080, cy=2150, speed=0.8, w=1)],
             els=[dict(type="chip", at="@Team", text="JAUNE OU BLANC ?", y=330, size=40)]),
        dict(text="Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:C068.mov", start=6.0, zoom=1.15, cx=1000, cy=1960, speed=0.8)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_yellow_gold_en_v1",
    texts=[
        "Is white gold *over*? The numbers are in.",
        "In the US, {39=thirty-nine} percent of {2025=twenty twenty-five} engagement rings were *yellow* gold.",
        "That's up {140=a hundred and forty} percent in five years, according to The *Knot*.",
        "Meanwhile, white gold keeps *sliding*.",
        "At {Beto=Bay-toe}: yellow, white or rose, in {14=fourteen} or {18=eighteen} karat. Team yellow, or team *white*? Comment.",
        "Free consultation with Rayane, link in bio.",
    ],
    swap={"TENDANCE": "TREND", "39 %": "39%", "@pour": "@percent", "+140 % EN 5 ANS": "+140% IN 5 YEARS", "@cinq": "@five",
          "JAUNE OU BLANC ?": "YELLOW OR WHITE?", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
