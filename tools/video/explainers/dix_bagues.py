# Actualité (~32 s) : 10 bagues et 2 bijouteries avant de choisir (États-Unis).
# Source : The Knot, Real Weddings Study 2026 (couples des États-Unis mariés en 2025), résumé par Rapaport (19 févr. 2026) :
# 2 bijouteries et 10 bagues vues en moyenne ; 64 % ont acheté en magasin (FAITS.md). Toujours « aux États-Unis ».
# Faits de Beto (brief §3, §6) : design 3D en 48 h, révisions incluses, consultation gratuite (1 h) en personne à Montréal
# ou en vidéo. Aucun prix. Première image : plateau de bagues (F1621780, jamais publié).
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_dix_bagues_v1",
    voice="pocket:estelle",
    music="465", music_vol=0.22,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="*Dix* bagues. Deux bijouteries.",
             shots=[dict(clip="b1621780", start=0.0, zoom=1.15, speed=0.75)],
             els=[SCRIM_TOP, dict(type="kicker", text="L'ACTUALITÉ", y=250, size=34, ls=8),
                  dict(type="title", text="10 bagues", y=440, size=150, italic=True, color=GOLD, push=True)]),
        dict(text="C'est ce que les couples regardent, en moyenne, avant de choisir leur bague, aux États-Unis.",
             shots=[dict(clip="b1621466", start=0.0, zoom=1.15, speed=0.6, w=1), dict(clip="b1622069", start=0.0, zoom=1.15, speed=0.7, w=1)],
             els=[dict(type="chip", at="@moyenne", text="THE KNOT · 2026", y=330, size=38)]),
        dict(text="Et selon l'étude The Knot, {64=soixante-quatre} pour cent l'achètent encore en *magasin*.",
             shots=[dict(clip="b1624583", start=0.0, zoom=1.15, speed=0.7, w=1), dict(clip="b1621163", start=0.0, zoom=1.15, speed=0.55, w=1)],
             els=[dict(type="chip", at="@magasin", text="64 % EN MAGASIN", y=330, size=38)]),
        dict(text="Ils veulent la voir. La toucher. Et ils ont *raison*.",
             shots=[dict(clip="u:C074.mov", start=6.0, zoom=1.2, cx=1000, cy=2050, speed=0.8)]),
        dict(text="Chez {Beto=Béto}, il n'y a pas dix bagues en vitrine. Il y a la *tienne*, dessinée en 3D avec Rayane.",
             shots=[dict(clip="u:N1079341.mov", start=0.0, zoom=1.15, speed=0.75, w=1), dict(clip="u:N1080490.mov", start=0.0, zoom=1.15, speed=0.8, w=1)],
             els=[dict(type="chip", at="@dessinée", text="DESSINÉE EN 3D", y=330, size=38)]),
        dict(text="Ton rendu arrive en {48=quarante-huit} heures, et on le retouche jusqu'à ce qu'il soit *parfait*.",
             shots=[dict(clip="u:N1081159.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@heures", text="RENDU 3D EN 48 H", y=330, size=38)]),
        dict(text="Et toi, tu en as vu *combien* ? Dis-le en commentaire.",
             shots=[dict(clip="u:C056.mov", start=3.0, zoom=1.25, cx=1030, cy=2150, speed=0.8)],
             els=[SCRIM_TOP, dict(type="title", at="@combien", text="Et toi ?", y=420, size=120, italic=True, color=GOLD, push=True)]),
        dict(text="Consultation gratuite avec Rayane, à Montréal ou en vidéo : lien en bio.",
             shots=[dict(clip="u:N1086069.mov", start=0.0, zoom=1.2, speed=0.8, w=1), dict(clip="u:C068.mov", start=2.0, zoom=1.15, cx=1000, cy=1960, speed=0.8, w=1.2)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_ten_rings_en_v1",
    texts=[
        "*Ten* rings. Two jewelers.",
        "That's how many couples look at, on average, before choosing their ring, in the US.",
        "And according to The Knot's study, {64=sixty-four} percent still buy it in a *store*.",
        "They want to see it. To touch it. And they're *right*.",
        "At {Beto=Bay-toe}, there aren't ten rings in a display case. There's *yours*, designed in 3D with Rayane.",
        "Your render arrives in {48=forty-eight} hours, and we refine it until it's *perfect*.",
        "And you, how *many* have you seen? Tell us in the comments.",
        "Free consultation with Rayane, in Montreal or by video: link in bio.",
    ],
    swap={"L'ACTUALITÉ": "IN THE NEWS", "10 bagues": "10 rings", "@moyenne": "@average",
          "64 % EN MAGASIN": "64% IN STORE", "@magasin": "@store", "DESSINÉE EN 3D": "DESIGNED IN 3D", "@dessinée": "@designed",
          "RENDU 3D EN 48 H": "3D RENDER IN 48 H", "@heures": "@hours", "Et toi ?": "And you?", "@combien": "@many",
          "@Consultation": "@Free", "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio",
          "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
