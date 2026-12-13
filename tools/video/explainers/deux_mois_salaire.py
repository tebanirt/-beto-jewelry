# Controverse, court (~24 s) : « deux mois de salaire pour la bague ? Cette règle vient d'une pub ».
# Variante courte de six_bagues.py (X_six_bagues_v1, 12 déc. : le seul partage de la semaine), une seule idée gardée.
# Source : pubs de l'industrie du diamant aux États-Unis dans les années 1980 (BBC News, 16 mai 2014, « De Beers myth »,
# déjà citée dans six_bagues.py). Aucune marque nommée. La controverse vise une idée, jamais une personne ni un choix
# de client ; opinion dite « certains disent… ». Aucun prix.
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_deux_mois_salaire_v1",
    voice="pocket:estelle",
    music="434", music_vol=0.24,
    gap=0.2, tail=2.4,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Deux mois de salaire pour la bague ? Cette règle vient… d'une *pub*.",
             shots=[dict(clip="u:C077.mov", start=0.5, zoom=1.3, cx=1000, cy=2050, speed=0.8)],
             els=[dict(type="kicker", text="LA RÈGLE DES 2 MOIS", y=250, size=34, ls=8)]),
        dict(text="Dans les années {1980=quatre-vingt}, aux États-Unis, une campagne de l'industrie du diamant a lancé l'idée.",
             shots=[dict(clip="u:N1104619.mov", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1105228.mov", start=0.0, zoom=1.15, speed=0.8, w=1)],
             els=[SCRIM_TOP, dict(type="title", text="1980", y=440, size=170, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@campagne", text="UNE PUB, PAS UNE RÈGLE", y=640, size=36)]),
        dict(text="Certains disent qu'il faut s'y tenir. Nous, on pense que le bon budget, c'est le *tien*.",
             shots=[dict(clip="u:C041.mov", start=12.0, zoom=1.3, cx=1000, cy=1950, speed=0.8)]),
        dict(text="La consultation sert à ça : partir de ce que tu veux, et de ce que tu veux mettre.",
             shots=[dict(clip="b1624583", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1080295.mov", start=0.0, zoom=1.15, speed=0.8, w=1)]),
        dict(text="Toi, la règle des deux mois : *vrai* ou *pub* ? Réponds en commentaire.",
             shots=[dict(clip="u:C074.mov", start=12.0, zoom=1.3, cx=1000, cy=2050, speed=0.8)],
             els=[dict(type="chip", at="@Réponds", text="VRAI · PUB ?", y=330, size=40)]),
        dict(text="Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:C073.mov", start=3.0, zoom=1.2, cx=1040, cy=2100, speed=0.8)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_two_months_salary_en_v1",
    music="465",
    first_shots=[dict(clip="u:C074.mov", start=4.0, zoom=1.3, cx=1000, cy=2050, speed=0.8)],
    texts=[
        "Two months' salary for the ring? That rule came from… an *ad*.",
        "In the {1980s=nineteen eighties}, in the US, a diamond industry campaign launched the idea.",
        "Some say you should stick to it. We think the right budget is *yours*.",
        "That's what the consultation is for: starting from what you want, and what you want to spend.",
        "So, the two months rule: *true* or *ad*? Answer in the comments.",
        "Free consultation with Rayane, link in bio.",
    ],
    swap={"LA RÈGLE DES 2 MOIS": "THE 2-MONTH RULE", "1980": "1980s", "UNE PUB, PAS UNE RÈGLE": "AN AD, NOT A RULE", "@campagne": "@campaign",
          "VRAI · PUB ?": "TRUE · AD?", "@Réponds": "@Answer", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
